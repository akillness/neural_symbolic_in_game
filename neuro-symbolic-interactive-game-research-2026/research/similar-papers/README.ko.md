# TRACE-RPG 유사 논문 모음 (`similar-papers`)

본 폴더는 **TRACE-RPG**의 핵심 기여(*온톨로지/지식그래프 기반 런타임 커밋 게이트 + 모델 비종속성 + 게임 엔진 검증*)와 직접 비교되는 **2024–2026 유사 논문 원문 PDF** 및 비교 카탈로그를 모아둔 로컬 열람용 디렉터리입니다.  
모든 PDF는 공개 학술 아카이브(ICCC, ACL Anthology, AAAI OJS, arXiv)에서 `2026-12-07` 기준 확보·검증(`%PDF` + `pdfinfo`)되었으며, **로컬 연구 비교 열람 전용**(재배포 권리 가정 없음)입니다.

---

## 1. 수집 논문 목록 및 메타데이터

| # | 파일 / 링크 | 제목 및 저자 | 학회 / 연도 | 쪽수 | 원문 출처 | 확보 상태 (`2026-12-07`) |
|---|---|---|---|---:|---|---|
| 1 | [01-ivie-iccc2026.pdf](01-ivie-iccc2026.pdf) | **IVIE**: A Neuro-symbolic Approach to Incremental and Validated Generation of Interactive Fiction Worlds (Vaucher et al.) | ICCC 2026 | 10 | [ICCC'26](https://computationalcreativity.net/iccc26/papers/ICCC26_paper_47.pdf) | 로컬 PDF 확보 (기존 `abstract-comparison` 복제) |
| 2 | [02-knudge-emnlp2024.pdf](02-knudge-emnlp2024.pdf) | **KNUDGE**: Ontologically Faithful Generation of Non-Player Character Dialogues (Weir et al.) | EMNLP 2024 | 31 | [ACL Anthology](https://aclanthology.org/2024.emnlp-main.520/) | 로컬 PDF 확보 (기존 `abstract-comparison` 복제) |
| 3 | [03-pangea-aiide2024.pdf](03-pangea-aiide2024.pdf) | **PANGeA**: Procedural Artificial Narrative Using Generative AI for Turn-Based, Role-Playing Video Games (Buongiorno et al.) | AIIDE 2024 | 11 | [AAAI OJS](https://ojs.aaai.org/index.php/AIIDE/article/view/31876) | 로컬 PDF 확보 (기존 `abstract-comparison` 복제) |
| 4 | [04-story2game-arxiv2505.03547.pdf](04-story2game-arxiv2505.03547.pdf) | **STORY2GAME**: Generating (Almost) Everything in an Interactive Fiction Game (Zhou et al.) | arXiv 2025 | 8 | [arXiv:2505.03547](https://arxiv.org/abs/2505.03547) | 로컬 PDF 확보 (`486,165` B) |
| 5 | [05-word2world-arxiv2405.06686.pdf](05-word2world-arxiv2405.06686.pdf) | **Word2World**: Generating Stories and Worlds through Large Language Models (Nasir et al.) | arXiv 2024 | 11 | [arXiv:2405.06686](https://arxiv.org/abs/2405.06686) | 로컬 PDF 확보 (`2,685,105` B) |
| 6 | [06-symbolically-scaffolded-play-arxiv2510.25820.pdf](06-symbolically-scaffolded-play-arxiv2510.25820.pdf) | **Symbolically Scaffolded Play**: Designing Role-Sensitive Prompts for Generative NPC Dialogue (Figueiredo & Elumeze) | arXiv 2025 | 20 | [arXiv:2510.25820](https://arxiv.org/abs/2510.25820) | 로컬 PDF 확보 (`2,775,611` B) |
| 7 | [07-world-state-transformations-arxiv2605.24719.pdf](07-world-state-transformations-arxiv2605.24719.pdf) | **World-State Transformations** for Neuro-symbolic Interactive Storytelling (Góngora et al.) | arXiv 2026 | 9 | [arXiv:2605.24719](https://arxiv.org/abs/2605.24719) | 로컬 PDF 확보 (`3,191,858` B) |
| 8 | [08-beyond-state-consistency-arxiv2604.13824.pdf](08-beyond-state-consistency-arxiv2604.13824.pdf) | **Beyond State Consistency**: Behavior Consistency in Text-Based World Models (Huang et al.) | arXiv 2026 | 21 | [arXiv:2604.13824](https://arxiv.org/abs/2604.13824) | 로컬 PDF 확보 (`630,706` B) |
| 9 | *(외부 링크 전용)* | **Setting the DC**: Tool-Grounded D&D Simulations to Test LLM Agents (Zeng, Li et al.) | NeurIPS GenProCC 2025 | — | [OpenReview](https://openreview.net/forum?id=3Op7kJOvaD) | 자동 수집 `HTTP 403 Forbidden` — 브라우저 직접 열람 필요 |
| 10 | [10-ncp-bench-arxiv2608.08160.pdf](10-ncp-bench-arxiv2608.08160.pdf) | **NCP-Bench**: Can LLM Agents Stick to the Script? A Benchmark for Long-Horizon Consistency in Interactive Narratives (Ma et al.) | arXiv 2026 | 22 | [arXiv:2608.08160](https://arxiv.org/abs/2608.08160) | 로컬 PDF 확보 (`1,737,068` B) |

---

## 2. TRACE-RPG와의 핵심 차별점 요약

| 논문 | 주된 접근법 | 온톨로지·상태 검증 범위 | TRACE-RPG(`main.pdf`) 대비 부재 요소 |
|---|---|---|---|
| **IVIE** (ICCC 2026) | LLM 생성 + 기호 검증기 분리로 인터랙티브 픽션 생성 | 방·아이템·퍼즐의 구조적 정합성 | 역할 상속 $\times$ 사실 파생 **다중 단계(multi-hop) 연쇄 폐포**, 3-솔버(Clingo/Z3/OWL 2 RL) 교차 검증, **Godot 4.7.1 실시간 소크(5,000틱)** |
| **KNUDGE** (EMNLP 2024) | 상용 RPG(*The Outer Worlds*) 기반 온톨로지·로어 대화 벤치마크 | **저작 시점(authoring-time)** 설정 충실성 | 동적 퀘스트 단계($q_t$)에 연동된 **런타임 상태 커밋 게이트**, 무토큰 $\rho$ 자동 수정, 엔진 재생 해시 체인 |
| **PANGeA** (AIIDE 2024) | Unity RPG용 서사·레벨 생성 및 메모리 서버 기반 규칙 검증 | 1단계 규칙 검증 + LLM 보조 검증 | **비신뢰 모델 분리(상태 세탁 원천 차단)**, 다중 단계 연쇄 누출 차단, 60/120Hz 프레임 예산 실측 |
| **STORY2GAME** (arXiv 2025) | 스토리에서 Python 사전조건·효과 기반 텍스트 게임 코드 생성 | 오프라인 코드 생성 시 사전조건 검사 | 런타임 중 프론티어 모델 교체를 허용하는 **모델 비종속 커밋 계약**, 3-솔버 형식 동치, 엔진 비트 동등성 |
| **Word2World** (arXiv 2024) | 스토리 텍스트 → 2D 타일 맵 생성 파이프라인 | 공간 배치 일관성 | 실시간 NPC 비밀 공개·도달 가능성·단계 퇴행 차단 및 다중 턴 폐루프 검증 |
| **Symbolically Scaffolded Play** (arXiv 2025) | 역할 민감 프롬프트 스캐폴딩으로 NPC 대사 제어 | 프롬프트 수준 역할 제약 | 외부 **결정론적 커밋 게이트** 및 선언 외 자유 대사 우회(2단계 EN/KO) 선별 |
| **World-State Transformations** (arXiv 2026) | 뉴로-심볼릭 인터랙티브 스토리텔링의 상태 변환 모델링 | 텍스트 기반 세계 상태 전이 | **형식 KR 3종 동치 + 60Hz 붕괴 지점 실측**, 실제 게임 엔진(`Godot 4.7.1`) SHA-256 결정론적 재생 |
| **Beyond State Consistency** (arXiv 2026) | 텍스트 월드 모델의 상태·행동 일관성 평가 | 월드 모델 벤치마킹 | 커밋 게이트 **시그니처 보존(11/11) + 무토큰 자동 수정 $\rho$** + 실시간 게임 엔진 실증 |
| **NCP-Bench** (arXiv 2026) | 장기 상호작용 서사 일관성 벤치마크 | 대본 준수 벤치마크 측정 | 방어적 런타임 **커밋 차단 아키텍처** 및 60/120Hz 엔진 검증 부재 |
