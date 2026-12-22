---
title: "AI 코딩 에이전트의 기억을 검증 가능한 인수인계로: Zeta4G Pantry 플러그인 해부"
slug: 2026-12-22-zeta4g-pantry-codex-agent-memory
topic: zeta4
published_at: 2026-12-22T09:15:00+09:00
updated_at: 2026-12-22T11:30:00+09:00
summary: "zeta4lab/zeta4g-plugins로 공개된 Zeta4G Pantry(0.3.0-beta.2)는 Codex CLI 세션 사이의 설계 결정과 남은 검증 항목을 Zeta4G MCP 장기 기억과 로컬 체크포인트로 연결하는 플러그인이다. 8개 훅, 4개 스킬, Goal Contract와 PR 증거 체인, 그리고 최소 권한·OAuth 다중 기기 연동 구조까지 정리했다."
tags:
  - Zeta4G
  - Pantry
  - Codex
  - AI에이전트
  - MCP
  - 에이전트메모리
  - 개발워크플로우
generated_by: gemini
model: gemini-4-neon
series:
  slug: zeta4g-base-launch
  part: 4
  label: "4부 · 에이전트 메모리·Pantry"
  in_feed: false
---

# AI 코딩 에이전트의 기억을 검증 가능한 인수인계로: Zeta4G Pantry 플러그인 해부

## 한눈에 보는 Zeta4G Pantry

AI 코딩 에이전트로 며칠에 걸친 기능을 구현할 때 가장 자주 부딪히는 병목은 세션 단절이다. 어제 세션에서 합의한 아키텍처 제약이나 미처 돌리지 못한 회귀 테스트가 다음 세션으로 넘어가면 사라지고, 반대로 모든 대화 로그를 텍스트 파일에 쌓아 두면 컨텍스트가 오염되거나 민감한 비밀값이 저장소에 섞일 위험이 커진다.

[`zeta4lab/zeta4g-plugins`](https://github.com/zeta4lab/zeta4g-plugins)로 공개된 **`Zeta4G Pantry`**(GitHub 개발판 `0.3.0-beta.2`)는 이 문제를 해결하기 위해 Zeta4G Base와 `zeta4g-mcp` 위에 구축된 Codex CLI용 프로젝트 범위 장기 기억·인수인계 플러그인이다. 공식 한국어 README의 표현처럼 "오늘 내린 결정을 넣어 두고, 다음 작업 때 꺼내 쓰는" 식료품 저장고(pantry) 역할을 맡으며, 로컬 개발 체크포인트와 서버 측 개인 기억 저장·재확인(readback)을 결합해 **검증 가능한 인수인계(verified handoff)**를 구현한다.

![두 대의 개발 워크스테이션 사이에 배치된 유리 저장고의 구조화된 기억 카드가 지식 그래프 연결선으로 이어지는 Zeta4G Pantry 일러스트](./2026-12-22-zeta4g-pantry-codex-agent-memory/pantry-handoff-hero.webp)

*사진: Zeta4 Now 제작(AI 생성 이미지) · 출처: https://now.zeta4.net · 라이선스: Zeta4 Now 자체 제작*

| 항목 | Zeta4G Pantry (`0.3.0-beta.2`) 사양 |
|---|---|
| 저장소 · 상태 | [`zeta4lab/zeta4g-plugins`](https://github.com/zeta4lab/zeta4g-plugins), GitHub 프리뷰 `0.3.0-beta.2` |
| 실행 환경 | Codex CLI, Git, Python 3.11 이상 (Linux 및 Apple Silicon macOS 대상 검증) |
| 필수 백엔드 | 사용자가 직접 운영하는 Zeta4G Base(로컬 stdio 브리지) 또는 원격 HTTPS MCP 서버 (`/oauth/mcp` 또는 Bearer) |
| 구성 요소 | Codex 라이프사이클 **훅 8개** + 대화형 **스킬 4개** (`setup`, `doctor`, `status`, `handoff`) + `GOAL-CONTRACT` 검증 도구 |
| 내장 기억 온톨로지 | `decision`, `discovery`, `bugfix`, `constraint`, `preference`, `procedure`, `task`, `episode` (8종) + 사용자 정의 온톨로지 확장 가능 |
| 기본 보안 정책 | 읽기 전용(`read`) · 수동 세션(`manual`) 기본값, 정식 Git 루트·linked worktree 개별 등록, 텔레메트리 없음 |

아래 제타포랩 공식 유튜브 쇼츠는 코딩 에이전트와 전날 결정한 사항을 매 세션 다시 설명하지 않고 로컬 Zeta4G에 기억해 두는 문제의식을 1분 안에 요약해 보여 준다([영문 소개 쇼츠](https://www.youtube.com/shorts/DUCXGlKG7cA) 병행 공개).

[어제 정한 걸 오늘 또 설명하나요? | Zeta4G #Shorts — Zeta4Lab 공식 유튜브](https://www.youtube.com/shorts/eHxZfTOZGOA)

## 6단계 라이프사이클과 8개 Codex 훅의 작동 원리

Pantry는 단순한 프롬프트 모음이 아니다. Codex의 세션 시작부터 컨텍스트 압축, 도구 호출, 중단, 종료까지 전 과정을 **8개의 훅(hook)**으로 연결해 상태 유실과 무분별한 쓰기를 막는다.

```mermaid
flowchart LR
  Start["1. 세션 시작\n프로젝트 확인 · 작업 재개"] --> Title["2. 채팅 제목\n사용자 지정 제목 보호"]
  Title --> Work["3. 개발 관리\n구현 · 테스트 · 변경 검토"]
  Work <--> Ckpt["4. 컨텍스트 체크포인트\n중단 · 압축 후 복구"]
  Work --> End["6. 세션 마무리\n검증 결과 정리 · 인수인계"]
  Mem["5. Zeta4G MCP\n프로젝트별 개인 기억"] -->|"조회"| Start
  End -->|"승인 후 저장 · 재확인"| Mem
```

[`docs/lifecycle.md`](https://github.com/zeta4lab/zeta4g-plugins/blob/main/docs/lifecycle.md)에 명시된 8개 훅의 역할은 다음과 같다.

- **`SessionStart`**: 현재 Git 루트와 연결된 프로젝트 정책을 확인하고, 이전 세션의 미완료 체크포인트나 대기 중인 저장 항목을 점검한다.
- **`UserPromptSubmit`**: 제한된 어휘로 개발 요청을 분류하고 필요 시 체크포인트를 안내하며, 사용자가 직접 지정한 채팅 제목을 덮어쓰지 않도록 보호한다(자동 제목 지정은 기본 비활성, 명시적 옵트인).
- **`PreToolUse`**: 예약된 MCP 연결 이름(`my-zeta4g`), 승인된 프로젝트, 세션, 개인 쓰기 범위를 검사하고, 실제 저장 요청이 나가기 전에 로컬에 대기 저장(pending save) 상태를 기록한다.
- **`PostToolUse`**: 명시적 체크포인트를 검증하고 코드 편집 현황을 추적하며, 서버에 저장된 내용이 원래 세션과 일치하는지 대조한다.
- **`PreCompact`**: 대화가 길어져 컨텍스트 압축이 일어나기 직전에 마지막 진행 요약, Git 상태, 검증 플래그를 로컬 스냅샷으로 저장한다.
- **`Stop`**: 현재 Git 작업 트리 상태와 검토 완료 상태를 비교해 누락된 개발 검증(테스트·리뷰)이 있으면 턴당 최대 한 번 보완을 요청한다.
- **`Interrupt`**: 네트워크 끊김이나 강제 중단 시 진행 상황과 미확인 저장 영수증을 보존해 다음 세션에서 복구할 수 있게 한다.
- **`SessionEnd`**: 외부 MCP 호출 없이 로컬에서 세션 종료를 기록하고 임시 파일을 정리한다.

특히 중요한 설계 원칙은 **재확인(readback) 기반 검증**이다. 쓰기 권한이 있는 프로젝트라도 사용자가 대상 프로젝트와 정제된 요약을 검토·승인해야 저장이 이뤄지며, 반환된 메모리 ID를 다시 읽어 프로젝트·작성 에이전트·개인 범위·활성 상태·원래 세션 링크(`IN_SESSION`)가 모두 일치해야 비로소 검증된 인수인계로 인정한다. 서버가 일시적으로 응답하지 않더라도 로컬 체크포인트가 작업 흐름을 보존하며, 연결이 복구되기 전까지는 "미검증" 상태를 정직하게 표시한다.

## 4개 스킬과 Goal Contract · PR 증거 체인

사용자는 평소처럼 Codex와 대화하면서 Pantry가 제공하는 4개의 전용 스킬을 호출할 수 있다.

| 스킬 | 주요 역할 | 활용 예시 |
|---|---|---|
| `zeta4g-pantry:setup` | 현재 Git 체크아웃의 프로젝트·별칭·기기명·접근 권한 미리보기 및 비공개 정책 등록 | "Pantry로 이 저장소를 alpha 프로젝트에 연결할 설정을 미리 보여줘." |
| `zeta4g-pantry:doctor` | 외부 MCP 호출 없이 로컬 설정·정책·브리지 권한 진단 (`--server` 시 로컬 Base 상태 코드 확인) | "서버에 접속하지 말고 설정이 맞는지 확인해 줘." |
| `zeta4g-pantry:status` | 활성 프로젝트, 최근 연결 상태, 미확인 저장, 종료 대기 중인 수동 세션과 미완료 체크포인트 조회 | "확인이 덜 된 저장이나 종료 대기 중인 세션이 있어?" |
| `zeta4g-pantry:handoff` | 이전 개인 결정 회상, 남은 테스트·검토 항목 확인, 검증된 인수인계 저장 | "지난번에 결정한 내용과 남은 테스트를 확인하고 이어서 작업해 줘." |

복잡한 다단계 과제를 위해서는 [`GOAL-CONTRACT.md`](https://github.com/zeta4lab/zeta4g-plugins/blob/main/plugins/zeta4g-pantry/skills/handoff/GOAL-CONTRACT.md)와 보조 스크립트(`contract.py`)도 함께 제공된다. 막연한 요구사항을 관찰 가능한 완료 조건(`acceptance`), 작업 단위(`tasks`), 설계 결정(`decisions`), 차단 질문(`blockers`)을 담은 비공개 JSON 계약으로 구조화하고, 완료 시점에는 현재 Git 전체 커밋 SHA(`--current-revision`)와 대조해 오래된(stale) 테스트 증거가 섞이지 않도록 차단한다. 또한 `v1.1.0`에서 Zeta4G MCP에 추가된 `memory_by_pr` 조회와 연동해, 특정 PR의 최신 헤드 커밋을 기준으로 `review` → `implementation` → `verification` 세 역할의 기억 레코드가 정확히 연결되어 있는지 검증하는 `chain` 검사도 지원한다.

## 8종 내장 기억 온톨로지와 다중 기기 OAuth 보안 모델

Pantry는 Zeta4G의 내장 에이전트 메모리 온톨로지를 그대로 사용한다. `memory_save`는 `decision`, `discovery`, `bugfix`, `constraint`, `preference`, `procedure`, `task`, `episode` 여덟 가지 타입을 지원하며, 로컬에서 `zeta4g-mcp --memory-schema`로 전체 스키마를 조회할 수 있다. 팀이 장애 관리나 실험 추적처럼 별도의 도메인 모델을 쓰고 싶다면 별도 데이터베이스에서 `z4g ontology --help`로 커스텀 온톨로지를 독립적으로 설계할 수 있다.

보안과 프라이버시 설계 역시 보수적으로 잡혀 있다.

- **플러그인 자체에는 호스팅 계정·기본 엔드포인트·라이선스 키·텔레메트리가 전혀 없다.** 사용자가 직접 설치한 로컬 Zeta4G Base 또는 직접 운영하는 HTTPS 서버에만 연결한다.
- **최소 권한과 경로 격리**: `setup`의 기본값은 읽기 전용(`read`)과 수동 세션(`manual`)이며, 설정은 저장소 내부가 아닌 사용자 홈의 비공개 정책 파일(`~/.config/zeta4g-pantry/policy.json`)에 기록된다. 정식 Git 루트와 연결된 `git worktree`도 각각 명시적으로 등록해야 하며, 미등록 경로에서는 예약 연결(`my-zeta4g`) 호출을 훅이 차단한다.
- **다중 기기 OAuth 연동**: 노트북과 원격 리눅스 서버처럼 두 기기에서 같은 프로젝트 메모리를 공유할 때는 Zeta4G의 `zeta4g-auth` 기반 `/oauth/mcp` 원격 엔드포인트에 각 기기가 독립적으로 `codex mcp login my-zeta4g` 로그인을 수행한다. 인증 토큰 파일을 기기 사이에 복사할 필요가 없으며, 기기별 별칭(device alias)을 분리해 기록한다.
- **비밀값 유출 방지**: 플러그인은 대화 전문(transcript)을 읽지 않고 세션 ID, 필터링된 Git 메타데이터, 체크포인트 요약, 요청 지문(해시)만 로컬에 보관한다. API 키·토큰·원시 프롬프트는 체크포인트와 저장 요약에서 제외하도록 안내한다.

## 내 설정을 건드리지 않고 시험해 보기와 실제 설치 방법

Pantry는 사용자의 실제 Codex 설정을 건드리지 않고 임시 프로필에서 설치·스킬 발견·훅 목록·재설치·업데이트·제거까지 전 과정을 시연해 볼 수 있는 일회용 테스트 스크립트(`tests/install.py`)를 제공한다. OpenAI 계정이나 Zeta4G 라이선스 없이도 Git, Python 3.11+, Codex CLI만 있으면 바로 확인할 수 있다.

```bash
# 1. 저장소 복제 후 임시 프로필에서 안전하게 시연
git clone https://github.com/zeta4lab/zeta4g-plugins.git
cd zeta4g-plugins
python3 -B tests/install.py

# 2. 실제 Codex 프로필에 GitHub 프리뷰 설치
codex plugin marketplace add zeta4lab/zeta4g-plugins
codex plugin add zeta4g-pantry@zeta4g
```

설치 후에는 로컬 또는 원격 Zeta4G Base MCP 서버를 사용자 설정에 `my-zeta4g` 이름으로 연결하고, 작업할 Git 저장소에서 `zeta4g-pantry:setup` 스킬로 등록 미리보기를 검토한 뒤 적용한다. 마지막으로 Codex의 `/hooks` 메뉴에서 8개 훅 명령을 직접 확인해 신뢰할 항목만 승인하고 세션을 재시작하면 바로 사용할 수 있다.

## 자료 참고 및 한계

- 이 기사는 2026년 12월 21일 기준 공개 저장소 `zeta4lab/zeta4g-plugins`의 `0.3.0-beta.2` 문서(`README.ko.md`, `README.md`, `docs/connections.md`, `docs/lifecycle.md`, `docs/demo.md`, `docs/testing.md`, `GOAL-CONTRACT.md`, `PRIVACY.md`, `SECURITY.md`)를 바탕으로 작성했다.
- `Zeta4G Pantry`는 현재 GitHub 개발 프리뷰(`0.3.0-beta.2`) 단계이며, 공식 문서에서도 안정판 선언 전 Linux·Apple Silicon macOS 실환경 통합 검증과 패키징 점검이 추가로 예정돼 있음을 밝히고 있다.
- 플러그인 라이선스 역시 Zeta4G 서버와 동일하게 개인 및 직접 통제하는 인프라에서의 조직 내부 사용을 허용하며, 제3자 대상 유·무료 SaaS·호스팅·관리형 서비스 제공에는 별도 서면 허가가 필요하다(기존 Apache-2.0 부여분은 유지).

## 갱신 기록

- 2026-12-22: 제타포랩 공식 유튜브 채널(`@zeta4lab`)의 한국어·영문 Zeta4G 소개 쇼츠 영상과 재생 카드를 추가

## 출처

- [어제 정한 걸 오늘 또 설명하나요? | Zeta4G #Shorts — Zeta4Lab 공식 유튜브](https://www.youtube.com/shorts/eHxZfTOZGOA)
- [Still re-explaining yesterday's decisions? | Zeta4G #Shorts — Zeta4Lab 공식 유튜브](https://www.youtube.com/shorts/DUCXGlKG7cA)
- [zeta4lab/zeta4g-plugins — GitHub 저장소](https://github.com/zeta4lab/zeta4g-plugins)
- [Zeta4G Pantry 한국어 README](https://github.com/zeta4lab/zeta4g-plugins/blob/main/README.ko.md)
- [Zeta4G Pantry English README](https://github.com/zeta4lab/zeta4g-plugins/blob/main/README.md)
- [Pantry 연결 설정 가이드 (`docs/connections.md`)](https://github.com/zeta4lab/zeta4g-plugins/blob/main/docs/connections.md)
- [Pantry 훅·라이프사이클 및 복구 절차 (`docs/lifecycle.md`)](https://github.com/zeta4lab/zeta4g-plugins/blob/main/docs/lifecycle.md)
- [Pantry 임시 프로필 설치 시연 (`docs/demo.md`)](https://github.com/zeta4lab/zeta4g-plugins/blob/main/docs/demo.md)
- [Pantry 검증 범위 (`docs/testing.md`)](https://github.com/zeta4lab/zeta4g-plugins/blob/main/docs/testing.md)
- [Goal Contract 및 PR 증거 체인 규격 (`GOAL-CONTRACT.md`)](https://github.com/zeta4lab/zeta4g-plugins/blob/main/plugins/zeta4g-pantry/skills/handoff/GOAL-CONTRACT.md)
- [Pantry 개인정보 및 보안 정책 (`PRIVACY.md` · `SECURITY.md`)](https://github.com/zeta4lab/zeta4g-plugins/blob/main/SECURITY.md)

---

이 글은 공개 출처를 바탕으로 AI가 자동 생성한 초안을 검토해 발행했으며, 중요한 판단 전에는 연결된 원문을 확인해야 합니다.
