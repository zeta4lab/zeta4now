---
title: "Pantry 0.6.2와 Base v1.11.0에서 프로젝트 연결과 기록 권한이 나뉘는 지점"
slug: 2026-12-22-zeta4g-pantry-codex-agent-memory
topic: zeta4
published_at: 2026-12-22T09:15:00+09:00
updated_at: 2027-01-01T15:11:29+09:00
summary: "Codex·Claude Code·Antigravity CLI가 개인 프로젝트를 함께 쓰는 방법을 정리했다. Pantry의 요약 자동 저장과 Base v1.11.0에서 선택할 수 있는 작업 기록 전송은 서로 다른 권한을 쓴다."
tags:
  - Zeta4G
  - Pantry
  - Codex
  - ClaudeCode
  - AI에이전트
  - MCP
  - 에이전트메모리
  - 개발워크플로우
generated_by: codex
model: gpt-6
series:
  slug: zeta4g-base-launch
  part: 4
  label: "4부 · 에이전트 메모리·Pantry"
  in_feed: false
---

# Pantry 0.6.2와 Base v1.11.0에서 프로젝트 연결과 기록 권한이 나뉘는 지점

## 한 프로젝트를 두 장비에서 열 때

노트북에서 고친 버그를 서버에서 다시 살펴보려면 어느 프로젝트에 무엇이 남았는지 알아야 한다. [Zeta4G Pantry 0.6.2](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/v0.6.2)는 Codex, Claude Code, Antigravity CLI(`agy`)에서 개발 중 확인한 결정과 검증 결과를 다음 작업으로 넘긴다. 같은 소유자가 개인 프로젝트를 공유하더라도 각 클라이언트는 별도로 로그인하고 각자 세션을 쓴다.

일반 MCP 연결만으로도 그래프와 검색 도구를 호출할 수 있다. Pantry를 설치하면 개발 요청에 맞춰 로컬 체크포인트를 관리하고, 연결 정책에 따라 개인 메모리를 확인한다. 데이터베이스와 OAuth 서비스는 별도로 준비한다.

![두 대의 개발 워크스테이션 사이에 배치된 유리 저장고의 구조화된 기억 카드가 지식 그래프 연결선으로 이어지는 Zeta4G Pantry 일러스트](./2026-12-22-zeta4g-pantry-codex-agent-memory/pantry-handoff-hero.webp)

*사진: Zeta4 Now 제작(AI 생성 이미지) · 출처: https://now.zeta4.net · 라이선스: Zeta4 Now 자체 제작*

아래 제타포랩 공식 유튜브 쇼츠는 코딩 에이전트와 전날 결정한 사항을 매 세션 다시 설명하지 않고 로컬 Zeta4G에 기억해 두는 문제의식을 1분 안에 요약해 보여 준다([영문 소개 쇼츠](https://www.youtube.com/shorts/DUCXGlKG7cA) 병행 공개).

[어제 정한 걸 오늘 또 설명하나요? | Zeta4G #Shorts — Zeta4Lab 공식 유튜브](https://www.youtube.com/shorts/eHxZfTOZGOA)

## 연결과 저장을 따로 확인하는 이유

1. 소유자가 개인 폴더와 GitHub 소유자를 승인한다. 예를 들어 `~/github/example example`은 각 장비의 홈 아래에서 적용된다. `!~/github/example/private`처럼 로컬에만 둘 경로는 제외한다.
2. 개발 요청이 들어오면 클라이언트가 로컬 정책과 저장소를 대조한다. Base 1.9.0부터 허용된 저장소는 기존 연결을 재사용하거나 빈 프로젝트를 만들 수 있다. 수동 연결이 우선한다. 프로젝트가 생겨도 대화가 저장된 것은 아니다.
3. 클라이언트는 `memory_projects`로 실제 개인 프로젝트와 권한을 확인한다. 작업을 재개할 때는 검색 결과의 원본과 현재 코드를 대조한다. 저장한 경우에는 `memory_get`으로 원래 세션에 연결됐는지 확인한다.

```mermaid
flowchart LR
  Start["1. 시작\n경로 확인 · 작업 재개"] --> Opt["2. 한 번 정리\n내장 프롬프트 정리"]
  Opt --> Work["3. 개발\n구현 · 테스트 · 리뷰"]
  Work <--> Ckpt["4. 로컬 체크포인트\n중단 · 압축 후 복구"]
  Work --> End["6. 마무리\n검증 확인 · 인수인계"]
  Mem["5. 직접 운영하는 Zeta4G MCP\nmy-zeta4g (선택)"] -->|"범위 제한 조회"| Start
  End -->|"승인된 저장 · memory_get 재확인"| Mem
```

## 요약, 비밀 값, 작업 기록에 적용되는 설정

**요약 자동 저장.** Pantry 0.6.2에서는 개인 쓰기 권한으로 등록한 작업 폴더의 자동 저장이 기본으로 켜진다. 작업마다 검토한 비식별 요약을 최대 한 건 남긴다. 폴더별로 해제할 수 있고, 지원 서버에서 Codex와 Claude Code는 계정 설정과 프로젝트 제외도 확인한다. 공유 전용, 읽기 전용, 로컬 전용 경로에서는 자동 저장하지 않는다.

**비밀 값.** Base 1.10.0부터 소유자의 개인 CLI 연결에 `secrets`를 따로 허용할 수 있다. `z4g memory secret`이 명령 출력에서 값을 가려도 DB에는 평문으로 남는다. 백업과 내보낸 파일을 보호해야 한다.

**작업 기록.** [Base v1.11.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.11.0)의 `z4g memory work` 명령은 세션, 한 차례의 작업, 단계 묶음과 수정 내역을 받는다. 운영자가 개인 CLI 연결의 `records`에 허용한 에이전트 이름만 사용할 수 있다. 원문 요청과 도구 출력도 포함될 수 있고 요약 필터가 적용되지 않는다. 전송할 내용을 먼저 검토해야 한다. 업그레이드 자체가 기록 수집을 켜지는 않는다.

작업 단계가 순서와 다르게 도착해도 같은 요청을 재전송할 수 있다. 마지막 번호가 한 번 확정되면 바꿀 수 없다. 앞부분이 빠졌다면 서버는 검토 표시를 미루고 재시도를 요청한다.

## 설치와 연결을 각각 확인하는 법

[클라이언트별 설치 안내](https://github.com/zeta4lab/zeta4g-plugins/wiki/Install-and-Update)에 따라 Codex와 Claude Code는 각 마켓플레이스를, Antigravity CLI는 패키지 폴더를 사용한다. 활성 설치본은 한 개씩 유지한다. Codex에서는 `/hooks`를 열어 이벤트 9개에 연결된 명령 10개를 확인한다. `PreToolUse`에는 MCP 호출과 Bash 명령을 검사하는 훅이 하나씩 있다. 검토 후 신뢰한 훅을 승인하고 Codex를 다시 연다. Bash 훅은 승인해야 `z4g` 로그인 파일을 실수로 읽는 명령을 검사한다. 훅이 실패하면 명령이 실행될 수 있다.

신뢰한 0.6.2 소스에서 Git, Python 3.11 이상과 해당 CLI를 준비한 다음 아래 명령 중 사용할 클라이언트의 시험만 실행할 수 있다. 각 시험은 임시 프로필을 쓴다.

```bash
python3 -B -m tests.codex.install
python3 -B -m tests.claude.install
python3 -B -m tests.agy.install
```

설치 시험이 통과해도 실제 로그인과 프로젝트 권한은 각 클라이언트에서 확인해야 한다. `doctor`로 설치 상태를, `status`로 세션과 미확인 저장을 점검한다. 0.6.2에서는 기억 호출 검사가 지연되면 전송 전에 거절될 수 있다. 전송 여부가 불분명하다면 같은 저장을 새로 만들기 전에 기존 요청의 결과를 먼저 확인한다.

## 자료 참고 및 한계

- 플러그인에는 [`Zeta4G Workflow License 1.0`](https://github.com/zeta4lab/zeta4g-plugins/blob/main/LICENSE)이 적용돼 직접 통제하는 인프라에서의 개인·조직 내부 사용을 허용하며, 제3자 대상 유·무료 SaaS·호스팅·관리형·클라우드 서비스 제공에는 별도 서면 허가가 필요하다(기존 Apache-2.0 부여분 유지, 서버 라이선스 별도).

## 갱신 기록

- 2026-12-22: 제타포랩 공식 유튜브 채널(`@zeta4lab`)의 한국어·영문 Zeta4G 소개 쇼츠 영상과 재생 카드를 추가
- 2026-12-26: `Zeta4G Pantry 0.3.0-beta.12`(Codex CLI·Claude Code 동시 공개) 기준으로 전면 개정 — 범용 MCP와 Pantry 지원 클라이언트 구분, Codex 9개·Claude Code 8개 훅, 내장 프롬프트 정리, 계정 단위 개인 폴더·GitHub 소유자·저장소 승인, 선택형 개인 자동 저장·중복 처리, 최신 설치/시험 명령 및 Pantry·Base 공식 한국어 위키 링크를 반영
- 2027-01-01 · Pantry 0.6.2의 세 클라이언트와 Base v1.11.0의 프로젝트 연결, 요약 저장, 작업 기록 권한을 구분했다.

## 출처

- [Zeta4G Base v1.11.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.11.0)
- [Zeta4G Pantry v0.6.2](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/v0.6.2)
- [Zeta4G Base v1.10.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.10.0)
- [Pantry 0.6.2 README](https://github.com/zeta4lab/zeta4g-plugins/blob/v0.6.2/README.md)
- [Base OAuth · MCP](https://github.com/zeta4lab/homebrew-tap/wiki/Remote-Personal-OAuth-and-Memory-MCP-ko)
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
