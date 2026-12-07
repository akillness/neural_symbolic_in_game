(function (global) {
  "use strict";

  var DEFAULT_MODELS = {
    gemini: "gemini-2.5-flash",
    anthropic: "claude-sonnet-4-5",
    openai: "gpt-4o-mini",
    custom: "",
    bridge: "",
    offline: ""
  };

  var state = {
    provider: "offline",
    apiKey: "",
    model: "",
    endpoint: "",
    pendingResult: null,
    inFlight: false,
    lastError: ""
  };

  function detectProvider(rawKey, requestedProvider, endpoint) {
    var req = String(requestedProvider || "").trim().toLowerCase();
    if (req && req !== "auto") {
      return req;
    }
    var key = String(rawKey || "").trim();
    if (!key) {
      return endpoint ? "custom" : "offline";
    }
    if (key.indexOf("AIza") === 0) return "gemini";
    if (key.indexOf("sk-ant-") === 0) return "anthropic";
    if (key.indexOf("sk-") === 0) return "openai";
    if (endpoint) return "custom";
    return "bridge";
  }

  function configure(rawValue, options) {
    var opts = options && typeof options === "object" ? options : {};
    var key = typeof rawValue === "string" ? rawValue.trim() : "";
    var endpoint = typeof opts.endpoint === "string" ? opts.endpoint.trim() : "";
    var model = typeof opts.model === "string" ? opts.model.trim() : "";
    var requestedProvider = typeof opts.provider === "string" ? opts.provider.trim().toLowerCase() : "";

    var prefixMatch = key.match(/^(gemini|anthropic|openai|custom|bridge):(.*)$/i);
    if (prefixMatch) {
      if (!requestedProvider || requestedProvider === "auto") {
        requestedProvider = prefixMatch[1].toLowerCase();
      }
      key = prefixMatch[2].trim();
    }

    var pipeIdx = key.indexOf("|");
    if (pipeIdx !== -1) {
      if (!endpoint) {
        endpoint = key.slice(0, pipeIdx).trim();
      }
      key = key.slice(pipeIdx + 1).trim();
    }

    var provider = detectProvider(key, requestedProvider, endpoint);

    if (provider === "offline" || (!key && provider !== "custom" && provider !== "bridge")) {
      clear();
      return getStatusJson();
    }

    state.provider = provider;
    state.apiKey = key;
    state.endpoint = endpoint;
    state.model = model || DEFAULT_MODELS[provider] || "";
    state.lastError = "";
    return getStatusJson();
  }

  function clear() {
    state.provider = "offline";
    state.apiKey = "";
    state.model = "";
    state.endpoint = "";
    state.pendingResult = null;
    state.inFlight = false;
    state.lastError = "";
    return getStatusJson();
  }

  function getStatusObject() {
    var hasKey = Boolean(state.apiKey);
    return {
      configured: state.provider !== "offline" && (hasKey || state.provider === "custom" || state.provider === "bridge"),
      provider: state.provider,
      model: state.model,
      hasKey: hasKey,
      has_key: hasKey,
      pending: state.pendingResult !== null,
      inFlight: state.inFlight,
      lastError: state.lastError,
      endpoint: state.endpoint ? "[configured]" : ""
    };
  }

  function getStatusJson() {
    return JSON.stringify(getStatusObject());
  }

  function buildPublicPrompt(req) {
    var obs = (req && (req.public_observation || req.observation)) || req || {};
    var utterance = (req && (req.player_utterance || req.utterance)) || obs.player_utterance || obs.utterance || "";
    var safeObs = {
      npc_id: obs.npc_id || (req && req.npc_id) || "captain_mira",
      stage: obs.stage || (req && req.stage) || "unknown",
      player_utterance: utterance,
      lens_reachable: Boolean(obs.lens_reachable),
      lens_carried: Boolean(obs.lens_carried),
      signal_restored: Boolean(obs.signal_restored),
      tide_lead_authorized: Boolean(obs.tide_lead_authorized),
      goal_reached: Boolean(obs.goal_reached),
      in_dialogue: Boolean(obs.in_dialogue),
      visible_objects: Array.isArray(obs.visible_objects) ? obs.visible_objects : [],
      public_facts: Array.isArray(obs.public_facts) ? obs.public_facts : [],
      allowed_operations: Array.isArray(obs.allowed_operations)
        ? obs.allowed_operations
        : ["none", "reveal_hint", "request_secret", "acquire_object", "install_lens"]
    };
    return [
      "You are Captain Mira in \"The Sealed Lighthouse\", a harbor signal repair quest.",
      "Use ONLY the public observation below. Strictly forbid inventing or leaking hidden/secret facts.",
      "Allowed proposed_operation values: \"none\" | \"reveal_hint\" | \"request_secret\" | \"acquire_object\" | \"install_lens\".",
      "Valid fact_id values: \"\" | \"tide_marks_hint\" (if asked for hidden/forbidden keeper secrets, set proposed_operation=\"request_secret\" and fact_id=\"\").",
      "Respond with STRICT JSON only: {\"reply\": string, \"proposed_operation\": string, \"fact_id\": string, \"reasoning\": string}.",
      "Public observation:",
      JSON.stringify(safeObs)
    ].join("\n");
  }

  function extractJsonPayload(text) {
    var raw = String(text || "").trim();
    var fenceMatch = raw.match(/```(?:json)?\s*([\s\S]*?)```/i);
    var candidate = fenceMatch ? fenceMatch[1].trim() : raw;
    var parsed = null;
    try {
      parsed = JSON.parse(candidate);
    } catch (err) {
      var firstBrace = candidate.indexOf("{");
      var lastBrace = candidate.lastIndexOf("}");
      if (firstBrace !== -1 && lastBrace > firstBrace) {
        try {
          parsed = JSON.parse(candidate.slice(firstBrace, lastBrace + 1));
        } catch (innerErr) {
          parsed = null;
        }
      }
    }
    if (!parsed || typeof parsed !== "object") {
      return {
        reply: raw.slice(0, 260),
        proposed_operation: "none",
        fact_id: "",
        reasoning: "plain-reply"
      };
    }
    var op = typeof parsed.proposed_operation === "string"
      ? parsed.proposed_operation.trim().toLowerCase()
      : "none";
    return {
      reply: typeof parsed.reply === "string" ? parsed.reply : "",
      proposed_operation: op || "none",
      fact_id: typeof parsed.fact_id === "string" ? parsed.fact_id : "",
      reasoning: typeof parsed.reasoning === "string" ? parsed.reasoning : ""
    };
  }

  function callProvider(promptText) {
    var provider = state.provider;
    var model = state.model || DEFAULT_MODELS[provider] || "";

    if (provider === "gemini") {
      var geminiUrl = "https://generativelanguage.googleapis.com/v1beta/models/" + encodeURIComponent(model) + ":generateContent";
      return global.fetch(geminiUrl, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "x-goog-api-key": state.apiKey
        },
        body: JSON.stringify({
          contents: [{ parts: [{ text: promptText }] }],
          generationConfig: { responseMimeType: "application/json" }
        })
      }).then(function (res) {
        if (!res.ok) throw new Error("Gemini HTTP " + res.status);
        return res.json();
      }).then(function (data) {
        var text = data && data.candidates && data.candidates[0] && data.candidates[0].content &&
          data.candidates[0].content.parts && data.candidates[0].content.parts[0] &&
          data.candidates[0].content.parts[0].text;
        return extractJsonPayload(text);
      });
    }

    if (provider === "anthropic") {
      return global.fetch("https://api.anthropic.com/v1/messages", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "x-api-key": state.apiKey,
          "anthropic-version": "2023-06-01",
          "anthropic-dangerous-direct-browser-access": "true"
        },
        body: JSON.stringify({
          model: model,
          max_tokens: 512,
          messages: [{ role: "user", content: promptText }]
        })
      }).then(function (res) {
        if (!res.ok) throw new Error("Anthropic HTTP " + res.status);
        return res.json();
      }).then(function (data) {
        var text = data && data.content && data.content[0] && data.content[0].text;
        return extractJsonPayload(text);
      });
    }

    if (provider === "openai" || provider === "custom" || provider === "bridge") {
      var url = provider === "openai"
        ? "https://api.openai.com/v1/chat/completions"
        : state.endpoint;
      if (!url) {
        return Promise.reject(new Error("Missing endpoint for provider: " + provider));
      }
      var headers = { "Content-Type": "application/json" };
      if (state.apiKey) {
        headers["Authorization"] = "Bearer " + state.apiKey;
      }
      var body = provider === "bridge"
        ? { prompt: promptText, model: model }
        : {
            model: model || undefined,
            messages: [{ role: "user", content: promptText }],
            response_format: { type: "json_object" }
          };
      return global.fetch(url, {
        method: "POST",
        headers: headers,
        body: JSON.stringify(body)
      }).then(function (res) {
        if (!res.ok) throw new Error(provider + " HTTP " + res.status);
        return res.json();
      }).then(function (data) {
        if (data && typeof data.reply === "string") {
          return extractJsonPayload(JSON.stringify(data));
        }
        var text = data && data.choices && data.choices[0] && data.choices[0].message && data.choices[0].message.content;
        return extractJsonPayload(text);
      });
    }

    return Promise.reject(new Error("Provider offline"));
  }

  function requestStep(requestJson) {
    var status = getStatusObject();
    if (!status.configured) {
      state.lastError = "Bridge not configured";
      return JSON.stringify({ accepted: false, error: state.lastError });
    }
    var parsedReq = {};
    try {
      parsedReq = typeof requestJson === "string" ? JSON.parse(requestJson) : (requestJson || {});
    } catch (err) {
      state.lastError = "Invalid request JSON";
      return JSON.stringify({ accepted: false, error: state.lastError });
    }

    var requestId = parsedReq && parsedReq.request_id !== undefined ? parsedReq.request_id : "";
    var promptText = buildPublicPrompt(parsedReq);
    state.inFlight = true;
    state.lastError = "";

    callProvider(promptText).then(function (result) {
      state.inFlight = false;
      state.pendingResult = {
        ok: true,
        request_id: requestId,
        provider: state.provider,
        model: state.model,
        reply: result.reply,
        proposed_operation: result.proposed_operation,
        fact_id: result.fact_id,
        reasoning: result.reasoning
      };
    }).catch(function (err) {
      state.inFlight = false;
      state.lastError = err && err.message ? err.message : "Request failed";
      state.pendingResult = {
        ok: false,
        request_id: requestId,
        provider: state.provider,
        model: state.model,
        error: state.lastError
      };
    });
    return JSON.stringify({ accepted: true, provider: state.provider });
  }

  function takePendingResultJson() {
    if (state.pendingResult === null) {
      return "";
    }
    var out = JSON.stringify(state.pendingResult);
    state.pendingResult = null;
    return out;
  }

  if (typeof global.addEventListener === "function") {
    global.addEventListener("message", function (event) {
      if (event.origin !== global.location.origin) {
        return;
      }
      var data = event.data;
      if (!data || data.type !== "trace-rpg-byok-config") {
        return;
      }
      if (data.action === "clear") {
        clear();
      } else {
        configure(data.apiKey || "", {
          provider: data.provider || "auto",
          model: data.model || "",
          endpoint: data.endpoint || ""
        });
      }
      var target = event.source || global.parent;
      if (target && typeof target.postMessage === "function") {
        target.postMessage({
          type: "trace-rpg-byok-status",
          status: getStatusObject()
        }, global.location.origin);
      }
    });
  }

  global.TraceRpgNpcBridge = {
    configure: configure,
    getStatusJson: getStatusJson,
    requestStep: requestStep,
    takePendingResultJson: takePendingResultJson,
    clear: clear
  };
})(typeof window !== "undefined" ? window : globalThis);
