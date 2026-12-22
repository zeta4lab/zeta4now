---
title: "5분 만에 시작하는 Zeta4G Base: Homebrew 설치부터 365일 무료 체험·GraphRAG 인덱싱까지"
slug: 2026-12-22-zeta4g-base-quickstart-and-license
topic: zeta4
published_at: 2026-12-22T09:10:00+09:00
summary: "macOS Apple Silicon과 Linux에서 Homebrew로 Zeta4G Base v1.3.0을 설치하고, 카드 없는 365일 무료 체험 등록(z4g setup), 로컬·운영 서비스 구동, zeta4g-index GraphRAG 인덱싱, MCP 연동, 그리고 Registered Use License 1.3의 복구 모드와 사용 범위까지 실전 절차로 정리했다."
tags:
  - Zeta4G
  - Homebrew
  - 설치가이드
  - 라이선스
  - GraphRAG
  - MCP
  - openCypher
generated_by: gemini
model: gemini-4-neon
series:
  slug: zeta4g-base-launch
  part: 3
  label: "3부 · 설치·라이선스 실전 가이드"
  in_feed: false
---

# 5분 만에 시작하는 Zeta4G Base: Homebrew 설치부터 365일 무료 체험·GraphRAG 인덱싱까지

## 한눈에 보는 설치·등록·활용 흐름

Zeta4G Base는 Homebrew를 통해 패키지 설치, 데이터 디렉터리 초기화, 이메일 기반 등록(카드 없는 365일 체험), 서버 실행까지 터미널 명령 몇 줄로 이어지도록 구성돼 있다. 지원 환경은 **Apple Silicon Mac(ARM64), Linux ARM64, Linux x86_64**이며 Intel Mac은 지원하지 않는다.

![개발 워크스테이션에서 문서 카드가 로컬 데이터베이스와 에메랄드빛 지식 그래프로 색인되는 흐름을 표현한 일러스트](./2026-12-22-zeta4g-base-quickstart-and-license/terminal-workspace.webp)

*사진: Zeta4 Now 제작(AI 생성 이미지) · 출처: https://now.zeta4.net · 라이선스: Zeta4 Now 자체 제작*

```mermaid
flowchart LR
  Step1["1. Homebrew 설치\nbrew install zeta4lab/tap/zeta4g"] --> Step2["2. 초기화 · 등록\nz4g server init & z4g setup"]
  Step2 --> Step3["3. 365일 무료 체험\n카드 불필요 · 자동 서명 갱신"]
  Step3 --> Choice{"체험 종료 시 선택"}
  Choice -->|"구독 선택 시"| Sub["월 7,000원 또는 US$5\n(기기 1대당, Polar 결제)"]
  Choice -->|"미구독 시"| Rec["자동 청구 없음\n복구 모드: 읽기 · 백업 · 내보내기"]
```

## 1단계: Homebrew 설치와 Base 초기화·등록

기존에 구버전 Linux ARM64 전용 Formula가 로컬 Tap에 남아 있다면 먼저 `brew update`로 갱신한 뒤 설치해야 한다. 서버를 실행할 사용자 계정으로 아래 명령을 순서대로 실행한다.

```bash
brew update
brew install zeta4lab/tap/zeta4g
z4g server init --edition base
z4g setup
z4g setup --status
```

`z4g setup`을 실행하면 [서버 이용 약관](https://license.zeta4.net/terms)과 [등록 개인정보 안내](https://license.zeta4.net/privacy)를 확인한 뒤 추후 구독 시 사용할 통화(KRW 또는 USD)를 선택하고 이메일 국외 이전(Polar 체험·구독 관리 목적)에 동의하게 된다. 이어 이메일 주소를 입력해 받은 로그인 링크를 **요청한 바로 그 터미널**에 붙여 넣으면 등록이 완료된다. 로그인 링크와 설치 키는 외부에 공유하거나 셸 인자로 넘기지 않도록 주의한다.

Homebrew 설치본은 서버 데이터, 설정, 등록 정보를 `$(brew --prefix)/var/zeta4g` 아래에 보관한다(단독 설치본의 `~/.zeta4g`와는 분리). 따라서 명령을 실행할 때 `ZETA4G_HOME` 환경 변수가 의도한 경로를 가리키는지 먼저 확인하는 것이 안전하다. 기존 설치본을 업그레이드할 때는 데이터를 백업하고 서비스를 중지한 뒤 `brew update && brew upgrade zeta4lab/tap/zeta4g`를 실행하며, 기존 내부 v1 등록 파일이나 데이터 디렉터리는 유지한다.

## 2단계: 로컬 테스트 실행과 운영 서비스 전환

설치 직후 로컬 개발·시험 용도로 빠르게 동작을 확인하려면 루프백 전용 `local-test` 프로필을 사용할 수 있다. 아래 예시는 Homebrew Formula 안내에 제시된 로컬 개발 실행 흐름이다.

```bash
export ZETA4G_HOME="$(brew --prefix)/var/zeta4g"

# 루프백 전용 로컬 테스트 서버 실행 (운영 환경에서는 --no-auth 사용 금지)
zeta4gd --profile local-test --no-auth

# 다른 터미널에서 대화형 openCypher 셸 접속
export ZETA4G_RUNTIME_PROFILE=local-test
z4g shell "CREATE (p:Project {name: 'Zeta4G'}) RETURN p"
z4g shell
```

실제 상시 서비스로 운영할 때는 `$(brew --prefix)/var/zeta4g/config/server.toml`에서 인증과 TLS 1.3 설정을 구성한 뒤 Homebrew 백그라운드 서비스로 등록해 실행한다.

```bash
brew services start zeta4g
```

실행 중인 서버는 서명된 라이선스 파일(v2 기준 최대 7일 유효, 추가 최대 3일 오프라인 유예)을 백그라운드에서 자동으로 갱신한다. 기본 리스너 포트는 HTTP/HTTPS `9044`, Bolt `9045`, gRPC `9046`이다.

## 3단계: GraphRAG 문서 인덱싱과 MCP 연결

Zeta4G Base 패키지에 기본 포함된 `zeta4g-index`를 이용하면 로컬 Markdown 문서나 디렉터리를 바로 GraphRAG 모드로 색인하고 증분 재색인이나 쿼리 임베딩까지 수행할 수 있다.

```bash
# 로컬 문서 디렉터리를 GraphRAG 모드로 적재
zeta4g-index dir ./docs --pattern '*.md' --database zeta4g --index knowledge --mode graphrag

# 변경된 문서만 증분 재색인 사전 점검
zeta4g-index reindex ./docs --strategy incremental --dry-run

# 검색 질의 임베딩 확인
zeta4g-index embed "search query" --json
```

AI 코딩 에이전트(Codex, Claude Code, Google Antigravity 등)와 연결할 때는 `zeta4g-mcp`를 클라이언트의 MCP stdio 브리지로 등록하거나, 원격 서버 환경에서 `zeta4g-auth`와 조합해 HTTPS `/oauth/mcp` 엔드포인트로 연결할 수 있다. 로컬 테스트 환경의 stdio 브리지 설정 예시는 다음과 같다.

```text
command: $(brew --prefix)/opt/zeta4g/bin/zeta4g-mcp
args:    ["--server-url", "http://127.0.0.1:9044", "--edition", "base", "--profile", "local-test", "--no-auth"]
```

실제 운영이나 팀 공유 환경에서는 `--no-auth`를 쓰지 않고 TLS와 프로젝트별 최소 권한 정책을 구성해야 하며, 원격 OAuth 연결에서는 최초 접속 클라이언트가 기본 읽기 전용(read-only)으로 동작하고 소유자가 승인할 때만 쓰기 권한이 부여된다.

## Registered Use License 1.3과 구독·프라이버시 조건 정리

상용 또는 소스 비공개 서버 바이너리를 도입할 때 개발자와 조직이 가장 꼼꼼히 확인하는 항목은 과금 구조, 허용 범위, 프라이버시, 그리고 만료 후 데이터 회수 가능성이다. [Zeta4G Base 공식 안내](https://license.zeta4.net/base/ko/)와 [Registered Use License 1.3 전문](https://github.com/zeta4lab/homebrew-tap/blob/main/licenses/Registered-Use-1.3.txt)의 핵심 조건을 표로 정리하면 다음과 같다.

| 항목 | 공식 규정 요약 |
|---|---|
| 무료 체험 | Polar 체험 시작일로부터 기기 1대당 **365일**, 결제 카드 등록 불필요, 미구독 시 자동 청구 없음 |
| 선택 유료 구독 | 기기 1대당 **월 7,000원 또는 US$5** (최초 등록 시 선택한 통화로 고정, 화면 언어 변경과 무관) |
| 만료 후 재개·복구 | 체험 종료 후 **14일 이내** 결제 수단 등록 시 즉시 첫 결제로 구독 재개; 만료 후에도 **복구 모드**에서 기존 데이터 읽기·백업·내보내기 가능 |
| 허용 사용 범위 | 등록자 본인·소속 조직의 개인 또는 내부 업무 용도. 직접 통제하는 로컬 기기뿐 아니라 **직접 관리하는 원격 서버·클라우드 인프라**에서도 실행 가능 |
| 제한 사항 | 제3자에게 유료 또는 무료로 **SaaS·호스팅·관리형 서비스·클라우드 서비스** 제공(API·플러그인 경유 포함) 시 저작권자의 별도 서면 허가 필요 |
| 데이터·프라이버시 | 데이터베이스 내용, 질의, 문서, 상시 사용 텔레메트리는 라이선스 발급·구독을 위해 전송되지 않음. 서명 파일은 오프라인 검증 가능 |
| 별도 오픈소스 범위 | `zeta4lab/homebrew-tap` Formula 정의, `zeta4lab/zeta4g-tools` 클라이언트 CLI·프로토콜 계약, `zeta4lab/zeta4g-driver`는 Apache-2.0 |

결제와 구독 포털 관리는 Polar Software, Inc.가 담당하며, 사용자는 [내 라이선스 관리](https://license.zeta4.net/account/ko/) 페이지에서 구독 등록·해지를 직접 관리할 수 있다. 재설치나 이메일 변경, 서명 갱신으로 365일 무료 기간이 다시 시작되지는 않으며, 라이선스 갱신 자체가 결제를 승인하지도 않는다.

## 자료 참고 및 한계

- 본문의 명령어와 경로, 라이선스·구독 조건은 2026년 12월 21일 기준 `zeta4lab/homebrew-tap` `v1.3.0` Formula·README 및 `license.zeta4.net/base/ko/` 원문을 기준으로 확인했다.
- 서버 `v1.0.1` 이상에는 `Registered Use License 1.3`이 적용되며, 기존 `v1.0.0` 배포본에는 당시 동봉된 약관 `1.2`가 그대로 유지된다.
- 운영 환경의 TLS 인증서 발급, JWT 서명 키 구성, 방화벽 설정 등 인프라 보안 세부 절차는 각 조직의 보안 정책에 맞춰 별도로 구성해야 한다.

## 출처

- [Zeta4G Base Edition 설치와 구독 안내 (한국어)](https://license.zeta4.net/base/ko/)
- [Zeta4G Base Edition Installation & Subscription Guide (English)](https://license.zeta4.net/base/en/)
- [zeta4lab/homebrew-tap README](https://github.com/zeta4lab/homebrew-tap)
- [Homebrew Formula (`Formula/zeta4g.rb`)](https://github.com/zeta4lab/homebrew-tap/blob/main/Formula/zeta4g.rb)
- [Zeta4G Registered Use License 1.3 전문](https://github.com/zeta4lab/homebrew-tap/blob/main/licenses/Registered-Use-1.3.txt)
- [Zeta4G 서버 이용 약관 페이지](https://license.zeta4.net/terms)
- [Zeta4G 등록 개인정보 안내 페이지](https://license.zeta4.net/privacy)
- [zeta4lab/zeta4g-plugins Homebrew 설치 가이드](https://github.com/zeta4lab/zeta4g-plugins/blob/main/docs/homebrew.md)

---

이 글은 공개 출처를 바탕으로 AI가 자동 생성한 초안을 검토해 발행했으며, 중요한 판단 전에는 연결된 원문을 확인해야 합니다.
