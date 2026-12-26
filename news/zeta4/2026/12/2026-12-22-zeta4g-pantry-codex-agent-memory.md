---
title: "AI 코딩 에이전트의 기억을 검증 가능한 인수인계로: Zeta4G Pantry 0.3.0-beta.12 해부"
slug: 2026-12-22-zeta4g-pantry-codex-agent-memory
topic: zeta4
published_at: 2026-12-22T09:15:00+09:00
updated_at: 2026-12-26T13:30:00+09:00
summary: "zeta4lab/zeta4g-plugins로 공개된 Zeta4G Pantry 0.3.0-beta.12는 Codex CLI와 Claude Code를 함께 지원하는 프로젝트 범위 장기 기억·체크포인트 플러그인이다. 범용 MCP 클라이언트와의 구분, Codex 9개·Claude Code 8개 훅과 내장 프롬프트 정리, 계정 단위 개인 폴더·GitHub 소유자·저장소 승인, 선택형 개인 자동 저장과 기기 간 중복 처리, 공식 Pantry 위키 안내까지 정리했다."
tags:
  - Zeta4G
  - Pantry
  - Codex
  - ClaudeCode
  - AI에이전트
  - MCP
  - 에이전트메모리
  - 개발워크플로우
generated_by: gemini
model: gemini-4-neon-high
series:
  slug: zeta4g-base-launch
  part: 4
  label: "4부 · 에이전트 메모리·Pantry"
  in_feed: false
---

# AI 코딩 에이전트의 기억을 검증 가능한 인수인계로: Zeta4G Pantry 0.3.0-beta.12 해부

## 한눈에 보는 Zeta4G Pantry 0.3.0-beta.12

AI 코딩 에이전트로 며칠에 걸친 작업을 이어 갈 때 가장 잦은 병목은 세션 단절과 컨텍스트 압축이다. 어제 정한 아키텍처 제약이나 미처 끝내지 못한 검증 항목이 새 세션에서 끊어지기 쉽고, 그렇다고 대화 전문을 저장소에 쌓아 두면 컨텍스트가 흐려지거나 비밀값이 섞일 위험이 커진다.

[`zeta4lab/zeta4g-plugins`](https://github.com/zeta4lab/zeta4g-plugins)로 공개된 **`Zeta4G Pantry`**는 2026년 12월 21일 초기 Codex 프리뷰(`0.3.0-beta.2`)에서 빠르게 발전해, 2026년 12월 26일 현재 **Codex CLI**([`v0.3.0-beta.12`](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/v0.3.0-beta.12))와 **Claude Code**([`zeta4g-pantry--v0.3.0-beta.12`](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/zeta4g-pantry--v0.3.0-beta.12)) 두 클라이언트를 모두 지원하는 개발판 프리뷰 **`0.3.0-beta.12`**로 공개돼 있다. Pantry는 로컬 체크포인트로 오프라인 중단 복구를 유지하고, 원격 메모리를 연결한 경우 사용자가 직접 운영하는 Zeta4G Base `1.6.0`(또는 호환) 메모리 MCP 서비스와 대조해 **검증 가능한 인수인계(verified handoff)**를 구성한다.

도입 전에 **범용 MCP 클라이언트 연결**과 **Pantry 플러그인 지원 대상**을 명확히 구분할 필요가 있다. Zeta4G Base의 `zeta4g-mcp` 서버 자체는 Codex, Claude Code, Google Antigravity, `z4g memory` 같은 일반 MCP 클라이언트와 표준 프로토콜로 연결할 수 있다. 반면 체크포인트·훅·자동 저장 워크플로우를 제공하는 **`Zeta4G Pantry` 플러그인은 Codex CLI와 Claude Code만 공식 지원**하며, ChatGPT나 Antigravity(`agy`) 플러그인이 아니다. 전체 설치·운영 문서는 [Zeta4G Pantry 공식 위키(한국어)](https://github.com/zeta4lab/zeta4g-plugins/wiki/Home-ko)에 정리돼 있다.

![두 대의 개발 워크스테이션 사이에 배치된 유리 저장고의 구조화된 기억 카드가 지식 그래프 연결선으로 이어지는 Zeta4G Pantry 일러스트](./2026-12-22-zeta4g-pantry-codex-agent-memory/pantry-handoff-hero.webp)

*사진: Zeta4 Now 제작(AI 생성 이미지) · 출처: https://now.zeta4.net · 라이선스: Zeta4 Now 자체 제작*

| 항목 | Zeta4G Pantry (`0.3.0-beta.12`) 공개 사양 |
|---|---|
| 저장소 · 릴리스 | [`zeta4lab/zeta4g-plugins`](https://github.com/zeta4lab/zeta4g-plugins) — Codex [`v0.3.0-beta.12`](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/v0.3.0-beta.12) · Claude Code [`zeta4g-pantry--v0.3.0-beta.12`](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/zeta4g-pantry--v0.3.0-beta.12) |
| 지원 클라이언트 | **Codex CLI**, **Claude Code**(`2.1.357` 검증) 전용 — ChatGPT·Antigravity(`agy`) 플러그인 아님 |
| 필수 도구 · 대상 OS | Git(`/usr/bin/git`), 신뢰 `PATH`의 Python 3.11+, 선택적으로 계정 저장소 검증용 GitHub CLI(`gh`); Linux(x86_64·ARM64) 및 Apple Silicon macOS 대상 |
| 백엔드 요건 | 자체 데이터베이스·호스팅 계정·기본 주소·라이선스 키·텔레메트리 없음. 로컬 체크포인트는 오프라인 동작, 원격 메모리는 본인이 운영하는 **Zeta4G Base `1.6.0`**(또는 호환) `my-zeta4g` MCP 필요 |
| 스킬 · 훅 구성 | 공통 **4개 스킬**(`setup`, `doctor`, `status`, `handoff`) + **Codex 9개 훅**(`PermissionRequest` 포함) / **Claude Code 8개 훅**(`PreToolUse` 내 개별 검증) |
| 정책 파일 기본 경로 | Codex: `~/.config/zeta4g-pantry/policy.json` · Claude Code: `~/.config/zeta4g-pantry/claude-policy.json` |
| 공식 위키 | [Pantry 공식 위키(한국어)](https://github.com/zeta4lab/zeta4g-plugins/wiki/Home-ko) · [Base 공식 위키(한국어)](https://github.com/zeta4lab/homebrew-tap/wiki/Home-ko) |

아래 제타포랩 공식 유튜브 쇼츠는 코딩 에이전트와 전날 결정한 사항을 매 세션 다시 설명하지 않고 로컬 Zeta4G에 기억해 두는 문제의식을 1분 안에 요약해 보여 준다([영문 소개 쇼츠](https://www.youtube.com/shorts/DUCXGlKG7cA) 병행 공개).

[어제 정한 걸 오늘 또 설명하나요? | Zeta4G #Shorts — Zeta4Lab 공식 유튜브](https://www.youtube.com/shorts/eHxZfTOZGOA)

## 6단계 워크플로우, 클라이언트별 훅과 내장 프롬프트 정리

`0.3.0-beta.12`에서는 두 클라이언트 패키지가 동일한 4개 스킬(`setup`, `doctor`, `status`, `handoff`)과 6단계 개발 흐름을 공유하면서 각 CLI의 네이티브 훅 규격에 맞춰 동작한다.

```mermaid
flowchart LR
  Start["1. 시작\n경로 확인 · 작업 재개"] --> Opt["2. 한 번 정리\n내장 프롬프트 정리"]
  Opt --> Work["3. 개발\n구현 · 테스트 · 리뷰"]
  Work <--> Ckpt["4. 로컬 체크포인트\n중단 · 압축 후 복구"]
  Work --> End["6. 마무리\n검증 확인 · 인수인계"]
  Mem["5. 직접 운영하는 Zeta4G MCP\nmy-zeta4g (선택)"] -->|"범위 제한 조회"| Start
  End -->|"승인된 저장 · memory_get 재확인"| Mem
```

두 클라이언트 모두 `SessionStart`, `UserPromptSubmit`, `PreToolUse`, `PostToolUse`, `PreCompact`, `Stop`, `Interrupt`, `SessionEnd` 8개 훅 이벤트를 사용한다. **Codex는 여기에 9번째 훅 `PermissionRequest`를 추가**해 승인된 개인 작업 중 이미 검증된 단일 네이티브 메모리 호출을 허용하고, **Claude Code는 8개 훅 체계의 `PreToolUse` 안에서 개별 호출을 검증**한다. `SessionStart`는 체크아웃 정책·전역 위임·중복 플러그인 여부를 확인하고 미완료 체크포인트를 복구하며, `PreCompact`·`Interrupt`는 압축이나 강제 중단 시 진행 상태를 보존하고, `Stop`은 턴 종료만으로 커밋·푸시·배포·대화 종료를 수행하지 않으면서 누락된 개발 검증을 턴당 최대 한 번 요청한다.

새로 정비된 핵심 기능 중 하나가 `handoff` 스킬에 내장된 **프롬프트 자동 정리(Built-in Prompt Optimization)**다([인수인계·체크포인트·프롬프트 정리 위키](https://github.com/zeta4lab/zeta4g-plugins/wiki/Handoff-Checkpoints-and-Prompt-Optimization-ko)).

- **현재 모델에서 1회 정리**: `handoff`(`metadata.prompt-optimizer-owner: handoff`, `metadata.pantry-delegation: v1`)가 작업 `begin`이나 `pivot` 직전에 현재 실행 중인 모델 내부에서 목표·제약·제외 범위·완료 기준을 한 번만 정리한다. 추가 모델 호출이나 별도 옵티마이저 플러그인, 추가 저장소가 필요 없다.
- **중복 작업 방지와 생략 조건**: 선택형 전역 단축 연결(`$pantry` / `/pantry`, `setup-global`)을 쓰더라도 활성 설치본의 `handoff`에 한 번만 위임하며, 이미 명확한 요청·일반 대화·단순 질문·`setup`/`doctor`/`status`/연결 점검은 정리를 건너뛴다.
- **프롬프트 작성 전용 요청 보호**: "이 프롬프트만 다듬어 줘" 같은 요청에는 내부에 적힌 작업을 **실행하지 않고** 사용자의 언어로 초안 한 건만 돌려주며, 원문이나 재작성된 프롬프트는 체크포인트나 메모리에 저장하지 않는다.

복잡한 다단계 과제는 여전히 `GOAL-CONTRACT.md`와 `contract.py`(`--current-revision`으로 현재 Git 전체 커밋 SHA 대조)로 완료 증거를 검증할 수 있고, PR의 리뷰·구현·검증 체인은 Base `1.1.0+`의 `memory_by_pr` 도구로 정확히 조회한다(`memory_by_pr`가 없는 서버에서는 텍스트 검색으로 대체하지 않고 조회 불가로 보고한다). 수동 저장(`--mode write` 또는 모든 `shared` 저장)은 `memory_save`(8종 유형: `decision`, `discovery`, `bugfix`, `constraint`, `preference`, `procedure`, `task`, `episode`) 후 반드시 `memory_get`으로 ID·활성 상태·범위·프로젝트·작성 에이전트·기기·`IN_SESSION` 링크를 재확인해야 검증된 인수인계로 인정하며, 수동 세션 종료는 명시적 요청 시에만 고정된 일반 문구(`Work complete.` 등)로 처리한다.

## 계정 단위 개인 폴더·GitHub 소유자 승인, 저장소 연결과 원격 개인 OAuth

`Zeta4G Base 1.6.0`과 `Pantry 0.3.0-beta.12` 조합에서 가장 크게 달라진 점은 **다중 기기 계정 승인 흐름**이다([초기 설정·계정 승인 및 저장소 연결 위키](https://github.com/zeta4lab/zeta4g-plugins/wiki/Setup-Account-Approval-and-Repository-Binding-ko)). 예전처럼 기기마다 체크아웃을 일일이 수동 등록하는 방식 외에도, 소유자가 브라우저 계정 설정에서 홈 기준 폴더·GitHub 소유자 규칙과 저장소 연결을 한 번 승인해 두면 다른 기기의 Codex와 Claude Code가 파일이나 토큰을 복사하지 않고 규칙을 이어받을 수 있다.

1. **원격 개인 OAuth 연결(`my-zeta4g`)**: 각 기기와 클라이언트는 예약된 사용자 범위 MCP 이름 `my-zeta4g`(`my_zeta4g`)를 동일한 HTTPS `/oauth/mcp` 엔드포인트에 연결하고 각자 독립적으로 로그인한다(Codex는 `codex mcp login my-zeta4g --scopes memory:read,memory:write`, Claude Code는 `/mcp`). DB 관리용 `z4g auth login`과 혼동하지 않아야 하며, OAuth 토큰·세션 ID·`device.json`은 기기 사이에 절대 복사하지 않는다.
2. **개인 폴더와 GitHub 소유자 1회 승인(Base `1.6.0` `pantry_workspaces` 필요)**: 설치된 플러그인 경로(`PANTRY`)에서 `python3 -I -B "$PANTRY/hooks/manage.py" autosave --account`로 설정 주소를 확인해 브라우저에서 소유자 로그인 후 `~/github/example example`, `!~/github/example/private`처럼 홈 기준 상위 폴더·GitHub 소유자 쌍과 `!` 제외 규칙을 저장한다(허용·제외 각 최대 32개, `~/` 뒤 최대 12단계·192자; 홈 루트·회사/공유/혼합 폴더·저장소 자체·Pantry/`gh` 경로 금지). Base `1.5.0` 서버는 기기 전용 폴더 프로필까지만 지원한다.
3. **기존 개인 프로젝트에 저장소 1회 연결**: 신뢰하는 클론에서 `manage.py repository --project <프로젝트> --verify-current`로 숫자 소유자·저장소 ID 등록 줄을 확인해 브라우저에 등록한다(최대 128개). **대상 개인 프로젝트는 서버에 이미 존재해야 하며 Pantry는 프로젝트를 자동 생성하지 않는다.**
4. **로컬 선대조 및 엄격한 우선순위**: 개발 요청 시 훅은 GitHub에 문의하기 전에 실제 경로·Git worktree·소유자·제외 목록을 **로컬에서 먼저 검사**한 뒤, 적격 대상만 `gh`로 숫자 ID와 기본 브랜치 공통 커밋 이력(기본 브랜치 최근 100개 중 1개가 현재 HEAD 4,096개 이력 내 존재)을 검증한다. 포크, 아카이브 저장소, 복수 remote, URL 재작성, 중첩 클론은 제외된다. 또한 **명시적 체크아웃 등록**(`local`, `read`, `shared`, 수동 `personal`)과 **기기 전용 폴더 프로필**(`workspace_policy=device`)은 항상 계정 규칙보다 우선하며, 브라우저에서 폴더 목록을 수정하거나 지우면 다음 검사에서 기존 바인딩이 즉시 무효화된다.

## 선택형 개인 자동 저장과 기기 간 중복 처리

`Base 1.4.0+`(`1.6.0` 권장)와 `Pantry 0.3.0-beta.12`에서는 소유자가 브라우저에서 **개인 메모리 자동 저장(Personal Autosave)**을 선택적으로 승인할 수 있다([개인 메모리 자동 저장 및 중복 처리 위키](https://github.com/zeta4lab/zeta4g-plugins/wiki/Personal-Autosave-and-Deduplication-ko)).

- **기본 꺼짐 및 엄격한 적용 조건**: 자동 저장의 기본값은 **꺼짐(`unset`)**이며 플러그인 업그레이드로 켜지지 않는다. 서버에 이미 존재하는 개인 프로젝트에 연결된 **등록된 개인 OAuth 쓰기 체크아웃**에만 적용되며, 회사·공유·로컬 전용·미등록·읽기 전용 경로는 제외된다. 브라우저 설정에서 특정 개인 프로젝트 제외(최대 128개)나 즉시 철회가 가능하며, 체크아웃별 `autosave --disable` 로컬 예외가 계정 상속보다 우선한다. **세션 종료와 공유 메모리 저장은 항상 수동 승인**이 필요하며, 호스트 설정에서 `memory_save`를 일괄 자동 허용해서는 안 된다.
- **작업당 최대 1건·비식별 요약 규칙**: 코드 리뷰와 테스트 통과(`met=true`, `reviewed=true`, `verification=passed`)를 마친 경우에만 작업당 최대 1건을 저장한다. 자동 저장 허용 유형은 `decision`, `bugfix`, `discovery`, `procedure`, `episode` 5종이며, 제목 최대 54자·한 줄 본문 최대 270자 안에서 원문 프롬프트·소스 코드·로그·자격 증명·URL·개인정보·회사 자료를 제외한 비식별 요약만 허용한다.
- **같은 기기 및 다중 기기 중복 방지**: 같은 기기의 기본 프로필에서는 Codex와 Claude Code가 `~/.config/zeta4g-pantry/autosave/`에 해시된 예약 키만 공유(본문·토큰 미저장)한다. 여러 기기 사이에서는 서버가 유니코드 NFKC·소문자·단어 열 기준으로 정규화해 동일 개인 프로젝트의 동시 중복 제출을 원본 1건(`duplicate=true`)과 원래 `IN_SESSION` 연결로 통합하며, 경쟁 클라이언트는 새 세션을 만들지 않고 `memory_get`으로 원본을 검증한 뒤 `unchanged`로 마친다.
- **제약과 장애 복구**: 표현 단어가 크게 다르면 별개 기록으로 남을 수 있고, 기존 수동 저장과 자동 병합되지는 않는다. 서버 장애·오래된 `autosave_revision`·승인 철회 시 자동 저장은 즉시 중단되며 임의로 수동 저장으로 전환하지 않는다. 응답 유실 시에는 새 저장을 만들지 말고 원래 스레드에서 `status`의 `autosave_request_id`와 `memory_search`·`memory_get`으로 서버 영수증(`autosave_receipt`)을 대조한다.

## 임시 프로필 시험과 Codex · Claude Code 설치·업데이트

`0.3.0-beta.12`에서는 두 클라이언트 각각에 대해 실제 프로필·훅·로그인을 건드리지 않는 임시 프로필 시험 스크립트와, Linux 환경(두 CLI·OpenSSL·`bubblewrap` 보유 시)에서 두 클라이언트의 동시 저장 경합을 로컬 HTTPS 픽스처로 시험하는 스크립트를 제공한다.

```bash
# 1. 신뢰하는 저장소 복제 후 임시 프로필 시험 (실제 프로필 무변경)
git clone https://github.com/zeta4lab/zeta4g-plugins.git
cd zeta4g-plugins
python3 -B -m tests.codex.install
python3 -B -m tests.claude.install
# Linux에서 두 CLI + OpenSSL + bubblewrap 환경일 때 동시성 시험:
python3 -B -m tests.paired_session
```

실제 클라이언트 설치와 업데이트 명령은 클라이언트별로 구분된다([설치 및 업데이트 위키](https://github.com/zeta4lab/zeta4g-plugins/wiki/Install-and-Update-ko)).

```bash
# Codex CLI 설치 및 업데이트
codex plugin marketplace add zeta4lab/zeta4g-plugins
codex plugin add zeta4g-pantry@zeta4g
# 업데이트 시:
codex plugin marketplace upgrade zeta4g
codex plugin add zeta4g-pantry@zeta4g

# Claude Code 설치 및 업데이트 (신뢰하는 체크아웃 루트 기준)
claude plugin marketplace add "$PWD"
claude plugin install zeta4g-pantry@zeta4g --scope user
claude plugin details zeta4g-pantry@zeta4g
# 업데이트 시:
claude plugin marketplace update zeta4g
claude plugin update zeta4g-pantry@zeta4g --scope user
```

설치 또는 업데이트 뒤에는 각 클라이언트당 활성 Pantry 복사본을 **하나만** 유지하고, `/hooks`에서 Codex 9개·Claude Code 8개 훅 명령을 직접 검토·승인한 뒤 클라이언트를 **재시작**해야 한다. 이어 `doctor`(`doctor --json` 오프라인 진단)로 중복 플러그인·정책·전역 연결 상태를 점검할 수 있다. 다중 기기 병행 운영, Git worktree 등록, 오류 코드별 해결법은 [다중 기기 운영 및 문제 해결 위키](https://github.com/zeta4lab/zeta4g-plugins/wiki/Multi-Device-Operations-and-Troubleshooting-ko)와 [Zeta4G Homebrew Tap 공식 위키(한국어)](https://github.com/zeta4lab/homebrew-tap/wiki/Home-ko)에서 상세히 안내한다.

## 자료 참고 및 한계

- 이 기사는 2026년 12월 26일 기준 `zeta4lab/zeta4g-plugins`의 Codex 릴리스(`v0.3.0-beta.12`), Claude Code 릴리스(`zeta4g-pantry--v0.3.0-beta.12`), 공개 README 및 공식 한국어 Pantry 위키를 바탕으로 작성했다.
- `Zeta4G Pantry`는 현재 개발판 프리뷰(`0.3.0-beta.12`)이며 Codex CLI와 Claude Code(`2.1.357` 검증)만 지원한다. ChatGPT 및 Antigravity(`agy`) 플러그인은 제공하지 않는다.
- 계정 단위 개인 폴더 승인은 Base `1.6.0`의 `pantry_workspaces` 지원 구성 요소가 필요하며(Base `1.5.0`은 기기별 폴더 프로필만 지원), 자동 저장 중복 통합은 정규화된 단어 열이 일치하는 경우에 한한다.
- 플러그인에는 [`Zeta4G Workflow License 1.0`](https://github.com/zeta4lab/zeta4g-plugins/blob/main/LICENSE)이 적용돼 직접 통제하는 인프라에서의 개인·조직 내부 사용을 허용하며, 제3자 대상 유·무료 SaaS·호스팅·관리형·클라우드 서비스 제공에는 별도 서면 허가가 필요하다(기존 Apache-2.0 부여분 유지, 서버 라이선스 별도).

## 갱신 기록

- 2026-12-22: 제타포랩 공식 유튜브 채널(`@zeta4lab`)의 한국어·영문 Zeta4G 소개 쇼츠 영상과 재생 카드를 추가
- 2026-12-26: `Zeta4G Pantry 0.3.0-beta.12`(Codex CLI·Claude Code 동시 공개) 기준으로 전면 개정 — 범용 MCP와 Pantry 지원 클라이언트 구분, Codex 9개·Claude Code 8개 훅, 내장 프롬프트 정리, 계정 단위 개인 폴더·GitHub 소유자·저장소 승인, 선택형 개인 자동 저장·중복 처리, 최신 설치/시험 명령 및 Pantry·Base 공식 한국어 위키 링크를 반영

## 출처

- [Zeta4G Pantry 플러그인 공식 위키 (한국어)](https://github.com/zeta4lab/zeta4g-plugins/wiki/Home-ko)
- [설치 및 업데이트 — Pantry 공식 위키 (한국어)](https://github.com/zeta4lab/zeta4g-plugins/wiki/Install-and-Update-ko)
- [초기 설정·계정 승인 및 저장소 연결 — Pantry 공식 위키 (한국어)](https://github.com/zeta4lab/zeta4g-plugins/wiki/Setup-Account-Approval-and-Repository-Binding-ko)
- [개인 메모리 자동 저장 및 중복 처리 — Pantry 공식 위키 (한국어)](https://github.com/zeta4lab/zeta4g-plugins/wiki/Personal-Autosave-and-Deduplication-ko)
- [인수인계·체크포인트 및 프롬프트 정리 — Pantry 공식 위키 (한국어)](https://github.com/zeta4lab/zeta4g-plugins/wiki/Handoff-Checkpoints-and-Prompt-Optimization-ko)
- [다중 기기 운영 및 문제 해결 — Pantry 공식 위키 (한국어)](https://github.com/zeta4lab/zeta4g-plugins/wiki/Multi-Device-Operations-and-Troubleshooting-ko)
- [Zeta4G Homebrew Tap 공식 위키 (한국어)](https://github.com/zeta4lab/homebrew-tap/wiki/Home-ko)
- [Zeta4G Pantry v0.3.0-beta.12 (Codex 릴리스)](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/v0.3.0-beta.12)
- [Zeta4G Pantry zeta4g-pantry--v0.3.0-beta.12 (Claude Code 릴리스)](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/zeta4g-pantry--v0.3.0-beta.12)
- [zeta4lab/zeta4g-plugins — GitHub 저장소 및 README (한국어)](https://github.com/zeta4lab/zeta4g-plugins/blob/main/README.ko.md)
- [Pantry 계정 저장소 연결 안내 (`docs/account-repositories.ko.md`)](https://github.com/zeta4lab/zeta4g-plugins/blob/main/docs/account-repositories.ko.md)
- [Pantry 개인 자동 저장 안내 (`docs/personal-autosave.ko.md`)](https://github.com/zeta4lab/zeta4g-plugins/blob/main/docs/personal-autosave.ko.md)
- [Goal Contract 규격 (`plugins/codex/zeta4g-pantry/skills/handoff/GOAL-CONTRACT.md`)](https://github.com/zeta4lab/zeta4g-plugins/blob/main/plugins/codex/zeta4g-pantry/skills/handoff/GOAL-CONTRACT.md)
- [Pantry 개인정보·보안·라이선스 (`PRIVACY.md` · `SECURITY.md` · `LICENSE`)](https://github.com/zeta4lab/zeta4g-plugins/blob/main/SECURITY.md)
- [어제 정한 걸 오늘 또 설명하나요? | Zeta4G #Shorts — Zeta4Lab 공식 유튜브](https://www.youtube.com/shorts/eHxZfTOZGOA)
- [Still re-explaining yesterday's decisions? | Zeta4G #Shorts — Zeta4Lab 공식 유튜브](https://www.youtube.com/shorts/DUCXGlKG7cA)

---

이 글은 공개 출처를 바탕으로 AI가 자동 생성한 초안을 검토해 발행했으며, 중요한 판단 전에는 연결된 원문을 확인해야 합니다.
