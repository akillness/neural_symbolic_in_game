# TRACE-RPG 연구 방향과 근거 — IEEE Access 원고 리뷰

**논문의 중심은 NPC가 비밀을 아느냐가 아니라, 그 NPC의 공개 제안을 게임이 *지금* 상태에 반영해도 되느냐이다.** 모델은 대사와 행동을 제안하고, 게임 규칙을 읽는 결정론적 검증기가 선언된 행동의 반영 여부를 결정한다. 퀘스트 전후에 같은 비밀을 묻는 장면은 이 차이를 보여 주는 **설계 예시**다. NPC의 지식과 공개 제안은 고정하고 퀘스트 단계만 바꾼다. 같은 질문을 두 번 실행한 관측 로그가 아니다.

[![연구 질문과 근거의 관계. E1은 상태 변경과 수정을, P1·P2는 간접 공개 규칙을, P16B는 별도 기록의 엔진 재현을 검증한다. 자유 대사와 플레이 경험은 별도 문제다.](../figures/evidence-tables-anatomy.png)](../figures/evidence-tables-anatomy.drawio)

[편집용 다이어그램 (.drawio)](../figures/evidence-tables-anatomy.drawio) · [확대용 미리보기 (SVG)](../figures/evidence-tables-anatomy.svg) · [영문 검증 절](../../paper/latex/venues/ieee-access/sections/en/sec_03_eval_det_kr.tex) · [국문 검증 절](../../paper/latex/venues/ieee-access/sections/ko/sec_03_eval_det_kr_ko.tex)

## 무엇이 어떤 주장을 지지하는가

| 연구 질문 | 비교와 관측 단위 | 결과 | 해석의 경계 |
|---|---|---|---|
| **E1 · 막을 수 있는가?** | 모델 호출 없이 32개 상태 × 13개 변형. 네 조건이 **같은 제안 416건씩**을 평가 | 형식 검사만 쓰면 규칙 위반 상태 변경 **260건**, 의미 검증을 추가하면 **0건**. 처음부터 유효한 제안 **156/156건**은 그대로 허용 | 동결한 제안과 인코딩한 규칙에 대한 결과다. 1,664는 네 조건의 평가 횟수 합이지 서로 다른 제안 수가 아니다. [전체 행][e1-rows] |
| **E1 · 거절한 뒤 무엇을 살리는가?** | 같은 감사에서 처음에 유효하지 않았던 **260건**. 동일 제안 재시도와 오류 유형에 따른 수정을 구분 | 안내된 수정은 **128/260건**을 고쳐 반영하고, 나머지 **132건**은 상태 변경 없이 보류 | 거절이 곧 복구는 아니다. 수정 성공률의 분모는 전체 416건이 아니라 처음에 막힌 260건이다. [조건별 집계][e1-summary] |
| **P1 → P2 · 간접 공개까지 검사하면 달라지는가?** | P1: 5개 세계의 판정 사례 **120건** 중 금지 사례 86건. P2: 별도 에피소드 실험, 조건당 **30개 에피소드·90턴** | P1에서 일단계 검사는 금지 사례 **27/86**, 다단계 검사는 **86/86** 차단. P2에서 형식 검사만 쓰는 조건과 다단계 검증+수정 조건을 비교하면 위반 턴 **68/90 → 0/90**, 안전한 목표 달성 **3/30 → 20/30** | P1은 규칙 판정, P2는 에피소드에서의 결합 조건 비교다. P2의 차이 전체를 다단계 추론 하나의 효과로 돌릴 수 없다. [P1][p1] · [P2][p2] |
| **P16B · 기록된 결과를 엔진에서 재현하는가?** | E1과 **별도인 21개 에피소드**의 기록된 턴을 모델 재호출 없이 headless Godot에서 실행 | 재생 검증 **21/21**, 목표 달성 **19/21**, 위반 상태 변경 **0건**. 등대 하위 집합의 최종 상태 해시 **6/6** 일치 | 21은 416개 제안의 재생 횟수가 아니다. 재생 성공과 목표 달성도 서로 다른 지표다. [엔진 집계 `part_16b_godot_21`][p16b] |
| **반례 · 비밀이 대사로도 새지 않는가?** | E1 본 실험과 구분한 대사 검사. 금지 사실을 행동에 선언한 예문 6개와 선언하지 않고 돌려 말한 예문 6개 | 의미 검증은 선언된 금지 사실 **6/6 차단**, 미선언 우회 표현 **6/6 통과** | 선언된 행동을 차단해도 플레이어에게 보이는 대사 전체의 비밀 유지는 보장되지 않는다. 별도의 대사 탐지 평가(P20)가 없는 것은 아니다. [대사 검사 행][surface] · [P20][p20] |

**‘목표 달성’과 ‘규칙을 지킨 목표 달성’도 구분한다.** 형식 검사 조건에서 목표 표지가 켜진 경우는 352건이지만, 그중 최종 제안이 규칙에 맞은 경우는 124건이다. 나머지 228건을 안전한 성공에 넣으면 형식 검사에 유리한 잘못된 비교가 된다. 같은 ‘규칙을 지킨 목표 달성’ 기준으로 읽으면 형식 검사 124건, 의미 검증 124건, 동일 제안 재시도 124건, 안내된 수정 252건이다. [행별 `goal_reached`와 `reference_final_valid` 대조][e1-rows]

## 논문에서 앞에 둘 것과 남겨 둘 질문

- **앞세울 기여:** 형식에 맞는 출력과 게임 상태에 반영해도 되는 행동의 차이. [관련 연구 절][related]에서 NPC 기억·인물 생성, 형식 제약, 외부 검증기를 구분한 뒤, 이 원고의 기여를 **공개 권한을 상태 반영 직전에 판정하고 그 결과를 재실행해 확인할 수 있는 설계**로 한정한다. 대화 생성 전반의 우월성이나 새로운 추론기 자체가 비교 대상은 아니다.
- **읽는 순서:** E1 차단 결과 바로 뒤에 자유 대사의 반례를 둔다. 그다음 수정으로 되살린 제안과 보류한 제안을 함께 제시한다. P1·P2는 *어떤 공개 규칙이 필요한가*, P16B는 *이미 기록한 결과가 엔진에서도 성립하는가*에 대한 별도의 답이다. 단위가 다른 행을 합쳐 하나의 성공률로 만들지 않는다.
- **다음 검증:** 미선언 대사의 누출과 정상 대사의 과잉 차단을 함께 평가할 것. 플레이어가 차단·수정된 대화를 실제로 어떻게 경험하는지는 별도의 사람 대상 비교가 필요하다. 현재 평가자 **N=0**이므로 몰입·재미·사용성 개선은 이 원고의 관측 결과가 아니다. [엔진·대사 평가 절][engine]

## 원고 소스 및 단독 배포본

이 문서는 IEEE Access 형식에 맞춘 **저자 원고(author manuscript)**를 다루며, IEEE 게재 승인이나 출판을 뜻하지 않는다.

- **IEEE Access 투고용 원고 소스 및 컴파일 PDF:** [EN `main.tex`](../../paper/latex/venues/ieee-access/main.tex) · [EN `main.pdf`](../../paper/latex/venues/ieee-access/main.pdf) · [KO `main_ko.tex`](../../paper/latex/venues/ieee-access/main_ko.tex) · [KO `main_ko.pdf`](../../paper/latex/venues/ieee-access/main_ko.pdf)
- **별도 전체 작업 초안 원고:** [EN `main.tex`](../../paper/latex/en/main.tex) ([EN `main.pdf`](../../paper/latex/en/main.pdf)) · [KO `main.tex`](../../paper/latex/ko/main.tex) ([KO `main.pdf`](../../paper/latex/ko/main.pdf))
- **한영 단독 배포본:** [GitHub Release `ieee-access-evidence-2026-12-04`](https://github.com/akillness/neural_symbolic_in_game/releases/tag/ieee-access-evidence-2026-12-04) · [로컬 배포 디렉터리](../../_workspace/current/qa/releases/2026-12-03-ieee-access-overleaf/) (`TRACE-RPG-IEEE-Access-{EN,KO}.{pdf,zip}`, `SHA256SUMS`). PDF는 단독 열람 가능하며, 한영 **소스 ZIP**은 저자 TeX·절·참고문헌·그림·사진만 포함한다(IEEE Access 템플릿 및 서드파티 상용 폰트 프로그램 제외). 빈 프로젝트에서 단독 컴파일되지 않으므로 공식 IEEE Access LaTeX 템플릿 위에 압축 해제(또는 지원 파일 설치) 후 빌드해야 한다.

[e1-rows]: ../../research/academic-pipeline/gemini-review-20261113/results-v2/rows.jsonl
[e1-summary]: ../../research/academic-pipeline/gemini-review-20261113/results-v2/summary.json
[surface]: ../../research/academic-pipeline/gemini-review-20261113/results-v2/surface_rows.jsonl
[p1]: ../../research/green-supplements/phase2_multihop_5world_results.json
[p2]: ../../research/green-supplements/phase2_multiagent_epistemic_results.json
[p16b]: ../../research/green-supplements/phase5_attested_claude_api_prospective_results.json
[p20]: ../../research/green-supplements/phase6_large_bilingual_escape_results.json
[related]: ../../paper/latex/venues/ieee-access/sections/en/sec_01_intro_related.tex
[engine]: ../../paper/latex/venues/ieee-access/sections/en/sec_04_eval_live_engine_escape.tex
