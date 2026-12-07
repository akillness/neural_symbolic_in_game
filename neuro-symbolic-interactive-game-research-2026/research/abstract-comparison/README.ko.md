# TRACE-RPG 초록 비교: 무엇을 초록에 남길까?

비교 기준은 [TRACE-RPG의 영문 FDG 원고 첫 페이지](../../paper/latex/venues/fdg/main.pdf#page=1)다. 가장 먼저 **IVIE**를 나란히 읽는 것을 권한다. 두 초록의 길이는 비슷하지만, IVIE는 독자가 기억해야 할 결과를 하나의 질문, 즉 ‘상징적 검증을 더한 세계를 실제로 플레이할 수 있는가?’에 모은다. 반면 TRACE-RPG는 세계 상태 보호, 온톨로지 추론, 엔진 재생, 모델별 실패와 다국어 검사까지 한 문단에서 각각 입증하려 한다.

## 첫 페이지 세 장 나란히 읽기

| 논문 · 공식 출처 | TRACE-RPG와 만나는 지점 | 초록에 실제로 남긴 세부사항 |
|---|---|---|
| [① IVIE: A Neuro-symbolic Approach to Incremental and Validated Generation of Interactive Fiction Worlds](01-ivie.pdf#page=1) · Vaucher 외, ICCC 2026 · [학회 원문](https://computationalcreativity.net/iccc26/papers/ICCC26_paper_47.pdf) | LLM이 창작하고 상징적 검증기가 세계의 일관성을 확인한다. TRACE-RPG와 가장 가까운 **역할 분리** 사례다. | 약 **175단어**. 4단계 파이프라인이라는 구조는 명시하되, 사람 평가 결과는 정성적으로 설명한다. 퍼즐 제약 위반과 달성 불가능한 목표가 남았다는 한계도 같은 질문에 답한다. |
| [② Ontologically Faithful Generation of Non-Player Character Dialogues](02-ontologically-faithful-npc.pdf#page=1) · Weir 외, EMNLP 2024 · [ACL Anthology](https://aclanthology.org/2024.emnlp-main.520/) | NPC 대사가 설정과 퀘스트 지식에 맞아야 한다. 무엇을 말할 수 있는가를 다루지만 런타임 상태 변경을 검증하는 논문은 아니다. | 약 **140단어**. *The Outer Worlds*에서 가져온 KNUDGE의 난점을 ‘설정에 충실한 대사, 새 퀘스트 정보의 전달, 트리형 대화’ 세 가지로 구체화한다. 그 세부사항이 곧 **데이터셋의 기여**이므로 남기고 성능표는 되풀이하지 않는다. |
| [③ PANGeA: Procedural Artificial Narrative using Generative AI for Turn-Based, Role-Playing Video Games](03-pangea.pdf#page=1) · Buongiorno 외, AIIDE 2024 · [AAAI 학회 페이지](https://ojs.aaai.org/index.php/AIIDE/article/view/31876) | 플레이어의 자유 입력을 RPG 규칙과 맞추고 NPC 반응을 생성한다. 단, PANGeA의 검증은 LLM을 활용하며 TRACE-RPG의 결정론적 커밋 게이트와 다르다. | 약 **390단어**인 긴 대조 사례다. 프로토타입과 제거 실험을 모두 소개하고 여러 모델도 명시한다. 그래도 대표 수치는 **검증 시스템의 효과**로 묶인다. 예컨대 검증 전후 정확도는 Llama-3 (8B)에서 28%→98%, GPT-4에서 71%→99%다. 이는 TRACE-RPG의 안전하지 않은 커밋 비율과 다른 지표다. |

분량은 각 공식 PDF의 첫 페이지에서 제목·저자·저작권 고지·다음 절을 빼고 행바꿈을 정리한 영문 어절의 **근사치**다. TRACE-RPG FDG판도 약 **170단어**다. 이 세 편은 초록을 쓰는 서로 다른 방식을 비교하기 위한 사례이지, FDG의 분량 규정이나 분야 평균은 아니다.

## TRACE-RPG에서 하나만 남긴다면

**“생성기가 행동을 제안해도, 그 제안이 게임 상태를 바꿀 권한까지 갖지는 않는다.”** 첫 문장에 이 구분이 필요한 게임 상황을 두고, 방법은 결정론적 게이트가 거절하거나 수정을 안내한다는 데까지 설명하면 된다. 대표 근거로는 같은 제안을 검사한 E1 비교가 가장 직접적이다.

> Across the same 416 finite-graph proposals, schema-only validation allowed 260 unsafe commits, whereas the semantic gate allowed none.

[원고의 E1 결과표](../../paper/latex/venues/_shared/sec_eval_full.tex)에서 분모는 **조건당 416건**이다. 1,664는 네 조건에 걸친 평가 횟수이지 서로 다른 제안 수가 아니다. 이 비교는 검증 대상인 상태 변경에 한정된다. 모든 자유 대화에서 비밀 유출이 불가능하다는 결론은 아니다.

- **방법·부록으로:** 일곱 술어의 이름, 정리 번호, Godot 버전, 해시 판정 문자열. 초록에는 그 장치가 무슨 결정을 내리는지를 남긴다.
- **결과표로:** 모델별 8회 세분 결과, 파싱 실패 내역, 온톨로지·실드·다국어 검사의 개별 수치와 p값. 엔진 검증이 핵심이면 결정론적 재생으로 확인했다는 사실만 한 문장에 덧붙인다.
- **한계로:** 사람 평가는 아직 응답자가 없으므로 플레이 경험이 개선됐다는 근거로 쓰지 않는다. 평가하지 않은 부분과 게이트가 검사하지 않는 자유 텍스트의 범위를 구분한다.

공식 학회 배포본 확인일: **2026-12-04**. 세 PDF는 로컬 비교 열람용이며 재배포 권한을 가정하지 않는다. Jev(`jeo`, 로컬)로 후보의 주제 관련성을 재검토했고, 위 내용은 모델 점수가 아니라 각 PDF의 초록과 원고의 결과표에서 확인했다. 원고는 수정하지 않았다.
