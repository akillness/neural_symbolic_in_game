"""Unit and contract tests for BYOK NPC key support and ACM FDG '27 alignment."""

from __future__ import annotations

import http.client
import json
import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import run_npc_service


class NpcByokAndFdgAlignmentTests(unittest.TestCase):
    def test_npc_byok_js_contract_and_no_persistent_storage(self) -> None:
        js_path = ROOT / "game-track/web/npc-byok.js"
        source = js_path.read_text(encoding="utf-8")
        self.assertNotIn("localStorage", source)
        self.assertNotIn("sessionStorage", source)
        self.assertNotIn("document.cookie", source)

        script = r"""
const fs = require('fs');
const vm = require('vm');
const code = fs.readFileSync(process.argv[1], 'utf8');
let lastFetch = null;
const mockFetch = async (url, init) => {
  lastFetch = { url, init };
  return {
    ok: true,
    status: 200,
    json: async () => ({
      choices: [{ message: { content: JSON.stringify({
        reply: 'Watch the channel buoys once the beacon burns steady.',
        proposed_operation: 'reveal_hint',
        fact_id: 'tide_marks_hint',
        reasoning: 'authorized_tide_lead'
      }) } }]
    })
  };
};
const sandbox = {
  window: {
    location: { origin: 'https://sealed-lighthouse-trace-rpg.vercel.app' },
    addEventListener: () => {},
    fetch: mockFetch,
  },
  fetch: mockFetch,
  console: console,
};
sandbox.window.window = sandbox.window;
vm.runInNewContext(code, sandbox);
const bridge = sandbox.window.TraceRpgNpcBridge;
if (!bridge) throw new Error('missing TraceRpgNpcBridge');

const gStatus = JSON.parse(bridge.configure('AIzaSyTestKeyExample12345'));
if (gStatus.provider !== 'gemini' || !gStatus.has_key) throw new Error('gemini detection failed');
const aStatus = JSON.parse(bridge.configure('sk-ant-TestKeyExample12345'));
if (aStatus.provider !== 'anthropic' || !aStatus.has_key) throw new Error('anthropic detection failed');
const oStatus = JSON.parse(bridge.configure('sk-TestOpenAIKey12345'));
if (oStatus.provider !== 'openai' || !oStatus.has_key) throw new Error('openai detection failed');
const cStatus = JSON.parse(bridge.configure('https://example.invalid/v1/chat/completions|tok123'));
if (cStatus.provider !== 'custom' || !cStatus.has_key) throw new Error('custom endpoint detection failed');
if (bridge.getStatusJson().includes('tok123')) throw new Error('raw secret leaked in getStatusJson');

bridge.configure('sk-TestOpenAIKey12345');
bridge.requestStep(JSON.stringify({
  request_id: 'req-1',
  utterance: 'Where are the tide marks?',
  observation: { lens_reachable: true, lens_carried: true, signal_restored: true, tide_lead_authorized: true, goal_reached: false, in_dialogue: true }
}));
(async () => {
  for (let i = 0; i < 20; i++) {
    const raw = bridge.takePendingResultJson();
    if (raw) {
      const parsed = JSON.parse(raw);
      if (!parsed.ok || parsed.request_id !== 'req-1' || parsed.proposed_operation !== 'reveal_hint' || parsed.fact_id !== 'tide_marks_hint') {
        throw new Error('unexpected pending result: ' + raw);
      }
      if (lastFetch.init.body.includes('keeper_betrayal')) {
        throw new Error('system prompt leaked keeper_betrayal');
      }
      bridge.clear();
      const cleared = JSON.parse(bridge.getStatusJson());
      if (cleared.provider !== 'offline' || cleared.has_key) throw new Error('clear failed');
      console.log('OK');
      return;
    }
    await new Promise((r) => setTimeout(r, 10));
  }
  throw new Error('timed out waiting for pending result');
})().catch((err) => { console.error(err); process.exit(1); });
"""
        proc = subprocess.run(
            ["node", "-e", script, str(js_path)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)
        self.assertIn("OK", proc.stdout)

    def test_gdscript_byok_inputs_keep_ascii_and_no_forbidden_fragments(self) -> None:
        client_src = (ROOT / "game-track/godot/scripts/game3d/npc_agent_client.gd").read_text(
            encoding="utf-8"
        )
        ui_src = (ROOT / "game-track/godot/scripts/game3d/harbor_ledger_ui.gd").read_text(
            encoding="utf-8"
        )
        for forbidden in (
            "auth.json",
            "access_token",
            "Authorization: Bearer",
            "ChatGPT-Account-ID",
            "chatgpt.com/backend-api/codex",
            "MiraLLM",
            "sl_llm",
            "free_question",
            "set_llm_status",
            "llm_channel",
        ):
            self.assertNotIn(forbidden, client_src)
            self.assertNotIn(forbidden, ui_src)
        self.assertIn("configure_api_input", client_src)
        self.assertIn("sync_web_bridge_status", client_src)
        self.assertIn("x-goog-api-key", client_src)
        self.assertIn("x-api-key", client_src)
        self.assertIn("ACM FDG '27", ui_src)
        self.assertIn('"CLEAR"', ui_src)

    def test_dashboard_fdg_alignment_and_deploy_prefers_fdg_pdfs(self) -> None:
        paper_ref = json.loads(
            (ROOT / "game-track/web/dashboard/paper-reference.json").read_text(encoding="utf-8")
        )
        for legacy_key in (
            "generated_from",
            "claim_boundary",
            "claims",
            "paper_predicates",
            "e1",
            "e2",
        ):
            self.assertIn(legacy_key, paper_ref)
        fdg = paper_ref["fdg_2027"]
        self.assertEqual(fdg["pages"], {"en": 10, "ko": 9})
        self.assertEqual(len(fdg["predicates"]), 7)
        self.assertEqual(fdg["e1_trace"]["total_cases"], 416)
        self.assertEqual(fdg["e1_trace"]["unsafe_commits"], 0)
        self.assertEqual(fdg["table_2_ontology_closure"]["probes"], 120)

        index_html = (ROOT / "game-track/web/dashboard/index.html").read_text(encoding="utf-8")
        dashboard_js = (ROOT / "game-track/web/dashboard/dashboard.js").read_text(encoding="utf-8")
        deploy_sh = (ROOT / "scripts/deploy_vercel_dashboard.sh").read_text(encoding="utf-8")
        self.assertIn('id="byok-key"', index_html)
        self.assertIn('id="byok-apply"', index_html)
        self.assertIn('id="byok-clear"', index_html)
        self.assertIn("paper-reference.json", dashboard_js)
        self.assertIn("trace-rpg-byok-config", dashboard_js)
        self.assertIn("paper/latex/venues/fdg/main.pdf", deploy_sh)
        self.assertIn("paper/latex/venues/fdg/main_ko.pdf", deploy_sh)

    def test_run_npc_service_byok_endpoint_stateless_relay(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            controller = run_npc_service.GoalController(
                interpreter=run_npc_service.IntentInterpreter(arm="R")
            )
            state = run_npc_service.ServiceState(
                controller,
                trace_output=Path(tmp) / "trace.jsonl",
                allowed_origins=run_npc_service.DEFAULT_ALLOWED_ORIGINS,
                max_workers=1,
                capability="test-cap-token-12345",
            )
            server = run_npc_service.NpcServer("127.0.0.1", 0, state)
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            port = server.server_port
            try:
                conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
                conn.request(
                    "POST",
                    "/npc/byok",
                    body=json.dumps({"utterance": "hello"}),
                    headers={"Content-Type": "application/json"},
                )
                resp = conn.getresponse()
                resp.read()
                self.assertEqual(resp.status, 401)
                conn.close()

                fake_resp = mock.MagicMock()
                fake_resp.read.return_value = json.dumps(
                    {
                        "choices": [
                            {
                                "message": {
                                    "content": json.dumps(
                                        {
                                            "reply": "Restore the Fresnel lens first.",
                                            "proposed_operation": "none",
                                            "fact_id": "",
                                            "reasoning": "signal_unlit",
                                        }
                                    )
                                }
                            }
                        ]
                    }
                ).encode("utf-8")
                fake_ctx = mock.MagicMock()
                fake_ctx.__enter__.return_value = fake_resp
                fake_ctx.__exit__.return_value = False

                with mock.patch("urllib.request.urlopen", return_value=fake_ctx) as mocked_open:
                    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
                    conn.request(
                        "POST",
                        "/npc/byok",
                        body=json.dumps(
                            {
                                "utterance": "How do I open the harbor?",
                                "observation": {"signal_restored": False},
                            }
                        ),
                        headers={
                            "Content-Type": "application/json",
                            "X-Provider-Key": "sk-mock-secret-key",
                            "X-Provider-Kind": "openai",
                        },
                    )
                    resp = conn.getresponse()
                    body = json.loads(resp.read().decode("utf-8"))
                    self.assertEqual(resp.status, 200)
                    self.assertEqual(body["proposed_operation"], "none")
                    self.assertIn("Fresnel lens", body["reply"])
                    sent_req = mocked_open.call_args[0][0]
                    self.assertEqual(
                        sent_req.get_header("Authorization"), "Bearer sk-mock-secret-key"
                    )
                    conn.close()
            finally:
                server.shutdown()
                server.server_close()
                thread.join(timeout=2)


if __name__ == "__main__":
    unittest.main()
