---
title: "Zeta4G Base v1.11.0 시작하기, 테스트 홈 분리와 메모리 DB 업그레이드"
slug: 2026-12-22-zeta4g-base-quickstart-and-license
topic: zeta4
published_at: 2026-12-22T09:10:00+09:00
updated_at: 2027-01-01T15:11:29+09:00
summary: "Apple Silicon Mac과 Linux에서 Zeta4G Base v1.11.0을 설치하고 별도 홈에서 Cypher와 GraphRAG를 시험한다. 기존 사용자에게는 백업과 서비스 전환, 메모리 온톨로지 등록 순서를 안내한다."
tags:
  - Zeta4G
  - Homebrew
  - 설치가이드
  - 라이선스
  - GraphRAG
  - MCP
  - openCypher
generated_by: codex
model: gpt-6
series:
  slug: zeta4g-base-launch
  part: 3
  label: "3부 · 설치·라이선스 실전 가이드"
  in_feed: false
---

# Zeta4G Base v1.11.0 시작하기, 테스트 홈 분리와 메모리 DB 업그레이드

## 한눈에 보는 설치·등록·활용 흐름

Zeta4G Base `v1.11.0`은 공식 Homebrew Tap(`zeta4lab/homebrew-tap`) 전용으로 배포되며 **Apple Silicon Mac(ARM64), Linux ARM64, Linux x86_64**를 지원한다(Intel Mac 미지원). 패키지 설치, 데이터 홈 초기화, 이메일 기반 등록(카드 없는 365일 체험), 로컬 쿼리 확인까지 몇 줄의 터미널 명령으로 시작할 수 있으며, 운영 환경 TLS·mTLS 준비나 세부 트러블슈팅은 [Zeta4G Homebrew Tap 공식 위키(한국어)](https://github.com/zeta4lab/homebrew-tap/wiki/Home-ko)에서 전체 절차를 확인할 수 있다.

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

## 1단계: Homebrew 설치와 Base 등록 (`z4g setup`)

일반 사용자 계정(root 금지)으로 아래 명령을 실행해 `v1.11.0` 패키지를 설치하고 5개 바이너리 버전을 확인한다. 로컬 Tap에 구버전 Linux ARM64 전용 Formula가 남아 있었다면 `brew update`로 먼저 갱신한다.

```bash
brew update
brew install zeta4lab/tap/zeta4g
zeta4gd --version && z4g --version && zeta4g-mcp --version && zeta4g-index --version && zeta4g-auth --version
```

`zeta4g-auth`는 선택 실행형 원격 OAuth 인가 서버로 `v1.2.0`부터 패키지에 포함되지만, Formula 설치만으로 `zeta4gd`나 `zeta4g-auth`가 자동 시작되지는 않는다.

Homebrew 설치본의 기본 서버 홈(`ZETA4G_HOME`)은 `$(brew --prefix)/var/zeta4g`(권한 `0700`)이며, 단독 설치본의 `~/.zeta4g`와는 분리된다. 이 실습은 예시의 `$HOME/.zeta4g-quickstart`처럼 전용 미사용 테스트 홈에서 진행한다. 이미 존재하는 경로라면 다른 미사용 경로를 선택해 모든 터미널에 동일하게 설정한다. 테스트 환경에 독립적으로 유효한 등록을 할 수 있을 때만 아래 명령을 실행한다.

```bash
export ZETA4G_HOME="$HOME/.zeta4g-quickstart"
z4g server init --edition base
z4g setup
z4g setup --status
```

`z4g setup`에서는 [서버 이용 약관](https://license.zeta4.net/terms)과 [등록 개인정보 안내](https://license.zeta4.net/privacy)를 확인하고 추후 구독 통화(KRW 또는 USD)를 선택한 뒤 국외 이전(Polar 체험·구독 관리)에 `yes`로 동의한다. 이어 이메일로 받은 로그인 링크를 **요청한 바로 그 터미널**에 붙여 넣으면 `$ZETA4G_HOME/license-v2/` 아래에 서명된 리스(`lease.json`)와 기기 설치 키(`install.pk8`)가 생성된다. 로그인 링크와 `license-v2/` 디렉터리는 외부에 공유하지 말고 별도 오프호스트 저장소에 백업해 두는 것이 안전하다. 기존 내부 v1 등록 파일(`registration.json`)이 있는 환경이라면 덮어쓰지 않고 그대로 유지한다.

## 2단계: 기존 운영 홈을 지키면서 로컬 테스트(`local-test`) 실행하기

빠른 시작 실습에서 가장 중요한 주의 사항은 **테스트 홈과 운영 홈의 분리**다. 공식 [로컬 빠른 시작 위키](https://github.com/zeta4lab/homebrew-tap/wiki/Local-Quickstart-and-Graph-Queries-ko)가 강조하듯, 기본 경로 `$(brew --prefix)/var/zeta4g`는 `brew services` 운영 서비스가 사용하는 경로이기도 하다. **이미 데이터베이스가 들어 있거나 운영 중인 Homebrew 홈에서는 `local-test --no-auth` 실습을 실행하지 말아야 한다.** 기존 운영 환경이 있다면 별도의 미사용 테스트 홈과 비어 있는 루프백 포트를 사용하고, 실습 때문에 운영 등록 키를 복사하거나 실행 중인 서비스를 중단하지 않으며, 보존할 데이터가 있는 디렉터리에서 `--clean -y`를 절대 실행하지 않는다.

또한 Zeta4G Base의 기본 보안 프로필은 `production`이며, **`local-test`로 초기화한 저장소 디렉터리는 제자리에서 `production` 프로필로 전환할 수 없다(`SV-AUDIT-002`).** 로컬 테스트는 반드시 전용 미사용 테스트 홈에서 진행하고, 운영 전환 시에는 새 `production` 홈을 별도로 초기화한 뒤 JSON 스냅샷으로 데이터를 옮겨야 한다.

1단계에서 전용 테스트 홈을 초기화하고 유효한 등록을 완료했으며 기본 루프백 포트(`9044`·`9045`·`9046`)가 비어 있다면 다음과 같이 로컬 서버와 `z4g shell`을 바로 시험할 수 있다(다른 테스트 홈을 썼다면 두 터미널 모두 같은 경로로 `ZETA4G_HOME`을 맞춘다).

```bash
# 터미널 1: 미사용 테스트 홈에서 루프백 전용 로컬 테스트 서버 실행
export ZETA4G_HOME="$HOME/.zeta4g-quickstart"
zeta4gd --profile local-test --no-auth

# 터미널 2: 같은 테스트 홈과 local-test 프로필로 Cypher 쿼리 실행
export ZETA4G_HOME="$HOME/.zeta4g-quickstart"
export ZETA4G_RUNTIME_PROFILE=local-test
z4g shell "CREATE (n:Person {name: 'Ada'}) RETURN n.name"
z4g shell "MATCH (n:Person) RETURN n.name LIMIT 10"
```

포그라운드 대신 `z4g server start --profile local-test --no-auth`와 `z4g server status`로 로컬 백그라운드 프로세스를 다룰 수도 있으며, `z4g shell --format json`이나 `--database` 옵션으로 출력 형식과 대상 DB를 지정할 수 있다. 표준 Python(`neo4j`)·Node.js(`neo4j-driver`) 드라이버도 `neo4j://127.0.0.1:9045`에 바로 연결되며, Rust 애플리케이션은 별도 [zeta4g-driver 0.2.0](https://crates.io/crates/zeta4g-driver/0.2.0)을 사용할 수 있다(포트 `9045` 명시 필요; 라이브 실측은 Base `1.5.0` Linux ARM64 기준).

Homebrew 상시 운영 서비스를 구성할 때는 별도의 기본 서비스 홈(`$(brew --prefix)/var/zeta4g`)이 새 경로인 경우에만 초기화하고, `production` 프로필에서 TLS/mTLS 인증서·CRL, Ed25519 JWT 서명 키, 4종의 32바이트 데이터 보호 키, 일회용 부트스트랩 자격을 구성한 뒤 `brew services start zeta4g`로 `zeta4gd`를 실행한다(`brew services`는 `zeta4gd`만 관리하며 `zeta4g-mcp`·`zeta4g-auth`는 관리하지 않는다). 이때 명령 역할을 혼동하지 않아야 한다.

- **`z4g setup`**: Base 기기 등록·리스 갱신(`--renew`)·장비 이전(`--transfer`).
- **`z4g auth login`**: `zeta4gd` 관리용 gRPC/Bolt 자격 파일 생성(`z4g admin`, `z4g ontology`, `z4g shell`용).
- **`z4g memory login`**: 원격 HTTPS MCP OAuth(`/oauth/mcp`) 로그인(Codex·Claude Code의 `my-zeta4g` 로그인과 별개).

운영 환경 준비 체크리스트와 `/health`·`/metrics` 점검은 [로컬 빠른 시작 및 그래프 쿼리 위키](https://github.com/zeta4lab/homebrew-tap/wiki/Local-Quickstart-and-Graph-Queries-ko)를 참조한다.

## 3단계: GraphRAG 인덱싱·검색과 MCP 연결

패키지에 포함된 `zeta4g-index`로 로컬 Markdown 문서 디렉터리를 GraphRAG 모드로 적재하고 증분 재색인 사전 점검, 질의 임베딩, 전문 검색까지 터미널에서 바로 실행할 수 있다.

```bash
# 로컬 문서 디렉터리를 GraphRAG 모드로 적재
zeta4g-index dir ./docs --pattern '*.md' --database zeta4g --index knowledge --mode graphrag

# 변경 문서만 증분 재색인 사전 점검
zeta4g-index reindex ./docs --pattern '*.md' --strategy incremental --dry-run

# 설정된 임베딩 프로바이더로 질의 임베딩 생성
zeta4g-index embed "atomic MVCC snapshot GraphRAG"

# 적재 후 BM25 전문 검색 실행
z4g search fulltext --database zeta4g --index-name knowledge --query "notebook" --json
```

`v1.3.1`부터는 `zeta4g-index git git@github.com:org/private-repo --allow-ssh --branch main` 형태로 `ssh-agent`와 `~/.ssh/known_hosts`를 이용한 비공개 Git SSH 적재도 지원한다(예약 작업 `schedule`에서는 SSH 미지원). API 키를 쓰지 않는 오프라인 기본값(`local`/`local-hash`·`local-rules`)과 DB별 온톨로지 명령은 [CLI·온톨로지·검색·인덱서 위키](https://github.com/zeta4lab/homebrew-tap/wiki/CLI-Graph-Ontology-Search-and-Index-ko)에 정리돼 있다.

AI 코딩 에이전트나 범용 MCP 클라이언트(Codex, Claude Code, Google Antigravity 등)와 로컬 테스트 서버를 연결할 때는 클라이언트가 필요 시 `zeta4g-mcp`를 stdio로 실행하도록 등록한다. `zeta4g-mcp`의 기본 프로필도 `production`이므로 로컬 무인증 테스트 서버에 붙일 때는 `--profile local-test --no-auth`를 명시해야 한다.

```json
{
  "mcpServers": {
    "zeta4g": {
      "command": "zeta4g-mcp",
      "args": ["--server-url", "http://127.0.0.1:9044", "--edition", "base", "--profile", "local-test", "--no-auth"]
    }
  }
}
```

`--memory-policy`, `--personal-memory`, `--memory-accounts` 없이 실행하면 일반 그래프·RAG 도구(`cypher_query`, `hybrid_search`, `corpus_*`)가 노출된다. 메모리 전용 모드나 원격 HTTPS `/oauth/mcp`·`zeta4g-auth` 구성은 [원격 개인 OAuth 및 메모리 MCP 위키](https://github.com/zeta4lab/homebrew-tap/wiki/Remote-Personal-OAuth-and-Memory-MCP-ko)에서, Codex·Claude Code 전용 플러그인 설정은 4부와 [Zeta4G Pantry 공식 위키(한국어)](https://github.com/zeta4lab/zeta4g-plugins/wiki/Home-ko)에서 확인할 수 있다.

## 기존 설치를 올릴 때 지킬 순서

전용 테스트 홈에서 운영 홈으로 전환하기 전에 `ZETA4G_HOME`과 서비스 관리자가 가리키는 경로를 대조한다. 기존 데이터가 있는 홈에서 초기화 명령을 반복하지 않는다. Homebrew 설치만으로 정기 백업이 설정되지는 않는다.

1. 외부 요청을 막고 쓰기가 끝날 때까지 기다린다. Base를 가동한 상태에서 암호화 백업과 논리 스냅샷을 만든다. 등록 정보, 키, 설정과 인가 DB의 일관된 사본도 따로 보호한다. 개인 메모리에 저장한 비밀 값이 스냅샷에 포함될 수 있다.
2. 운영 중인 서비스를 중지하고 `brew update && brew upgrade zeta4lab/tap/zeta4g`를 실행한다. v2 등록은 `z4g setup --status`로 확인한다. 설치된 실행 파일 다섯 개의 버전이 모두 1.11.0인지 확인한 뒤 Base를 먼저 시작한다.
3. 기존 에이전트 메모리 온톨로지가 2.x라면 [메모리 설정 안내](https://github.com/zeta4lab/homebrew-tap/wiki/Remote-Personal-OAuth-and-Memory-MCP-ko)에 따라 새 `zeta4g-mcp --memory-schema` 출력을 같은 DB에 등록하고 `zeta4g-mcp --memory-init`을 실행한다. 일반 그래프 DB만 쓰면 이 단계가 필요 없다.
4. MCP와 인가 서비스를 차례로 시작한다. 기존 조회와 쓰기, 철회한 연결의 거절을 확인한 뒤 외부 요청을 다시 받는다. 작업 기록 전송 권한은 따로 부여할 수 있다.

1.10.0으로 복귀할 때는 외부 접속을 제한하고 MCP와 인가 서버를 멈춘다. 인가 서버를 먼저 되돌리고 `records` 필드가 있으면 제거한다. Base 1.10.0에서 온톨로지 2.1.0을 다시 등록하고 초기화한 다음 이전 MCP를 시작한다. 철회 내역과 서비스 재개 뒤 추가된 기록을 보존한다. 작업 단계가 들어 있는 보관 파일은 온톨로지 2.2.0을 지원하는 Zeta4G 1.11.0 이상의 도구로 복원한다.

장비 교체나 `install.pk8` 분실 시에는 새 장비에서 `z4g setup --transfer`로 등록을 이전할 수 있으며(이전 후 30일 쿨다운 적용), JSON 스냅샷 전환(`z4g admin export`/`import`)과 감사 로그 검증(`z4g admin audit verify`) 등 전체 런북은 [백업·복원·업그레이드 및 문제 해결 위키](https://github.com/zeta4lab/homebrew-tap/wiki/Backup-Restore-Upgrade-and-Troubleshooting-ko)에 수록돼 있다.

## Registered Use License 1.3과 구독·프라이버시 조건 정리

[Zeta4G Base 한국어 안내](https://license.zeta4.net/base/ko/), [설치 및 라이선스 위키](https://github.com/zeta4lab/homebrew-tap/wiki/Installation-and-Licensing-ko), [Registered Use License 1.3 전문](https://github.com/zeta4lab/homebrew-tap/blob/main/licenses/Registered-Use-1.3.txt)의 핵심 조건은 다음과 같다.

| 항목 | 공식 규정 요약 |
|---|---|
| 무료 체험 | Polar 등록 확인일로부터 기기 1대당 **365일**, 결제 카드 불필요, 미구독 시 자동 청구 없음 |
| 선택 유료 구독 | 기기 1대당 **월 7,000원 또는 US$5** (최초 등록 시 선택한 통화로 고정, 부가 세금은 Polar에서 확인) |
| 리스 갱신·만료·복구 | 실행 중인 서버가 서명된 v2 리스(최대 7일 유효 + 최대 3일 오프라인 유예)를 자동 갱신. 체험 종료 후 **14일 이내** 결제 수단 등록 시 즉시 첫 결제로 재개하며, 만료 후에도 **복구 모드**에서 기존 데이터 읽기·백업·내보내기 가능 |
| 허용 사용 범위 | 등록자 본인·소속 조직의 개인 또는 내부 업무 용도. 직접 통제하는 로컬 기기 및 **직접 관리하는 원격·클라우드 인프라**에서 실행 가능 |
| 제한 사항 | 제3자에게 유·무료로 **SaaS·호스팅·관리형·클라우드 서비스** 제공(API·플러그인 경유 포함) 시 저작권자의 별도 서면 허가 필요 |
| 데이터·프라이버시 | 데이터베이스 내용, 질의, 문서, 상시 사용 텔레메트리는 라이선스 발급·구독을 위해 전송되지 않음. 서명 파일은 오프라인 검증 가능 |
| 별도 오픈소스 범위 | `zeta4lab/homebrew-tap` Formula 정의(로고·상표 제외)와 `zeta4lab/zeta4g-driver`(`0.2.0`)는 Apache-2.0 (`zeta4lab/zeta4g-tools`는 Apache-2.0으로 보존된 `0.30.0` 보관 스냅샷) |

구독 등록과 해지는 Polar Software, Inc.가 처리하며 [내 라이선스 관리](https://license.zeta4.net/account/ko/)에서 직접 관리할 수 있다. 재설치나 이메일 변경, 리스 갱신으로 365일 체험 기간이 다시 시작되지는 않는다.

## 자료 참고 및 한계

- 설치 및 이용 조건은 [공식 설치 안내](https://license.zeta4.net/base/ko/)와 [Homebrew 위키](https://github.com/zeta4lab/homebrew-tap/wiki/Home-ko)를 기준으로 정리했다.
- 서버 `v1.0.1` 이상에는 `Registered Use License 1.3`이 적용되며, `v1.0.0` 배포본에는 당시 동봉된 `Registered Use License 1.2`가 유지된다.
- 운영 환경 TLS 인증서 발급, CRL 관리, 보호 키 생성, 방화벽 구성은 각 조직의 보안 정책에 맞춰 별도로 준비해야 한다.

## 갱신 기록

- 2026-12-26: Zeta4G Base `v1.6.0` 및 공식 한국어 위키와 대조해 테스트 홈 보호 경고, `local-test`→`production` 전환 불가 제약, `z4g auth`/`z4g memory`/`z4g setup` 구분, `zeta4g-index`·`z4g search` 검증 명령, 안전한 업그레이드·백업 요약, Base·Pantry 공식 위키 링크를 반영
- 2027-01-01 · Base v1.11.0 설치, 메모리 서비스 업그레이드와 복귀 절차를 반영했다.

## 출처

- [Zeta4G Base v1.11.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.11.0)
- [Zeta4G Homebrew Tap 공식 위키 (한국어)](https://github.com/zeta4lab/homebrew-tap/wiki/Home-ko)
- [설치 및 라이선스 — Base 공식 위키 (한국어)](https://github.com/zeta4lab/homebrew-tap/wiki/Installation-and-Licensing-ko)
- [로컬 빠른 시작 및 그래프 쿼리 — Base 공식 위키 (한국어)](https://github.com/zeta4lab/homebrew-tap/wiki/Local-Quickstart-and-Graph-Queries-ko)
- [CLI 그래프·온톨로지·검색·인덱서 — Base 공식 위키 (한국어)](https://github.com/zeta4lab/homebrew-tap/wiki/CLI-Graph-Ontology-Search-and-Index-ko)
- [원격 개인 OAuth 및 메모리 MCP — Base 공식 위키 (한국어)](https://github.com/zeta4lab/homebrew-tap/wiki/Remote-Personal-OAuth-and-Memory-MCP-ko)
- [백업·복원·업그레이드 및 문제 해결 — Base 공식 위키 (한국어)](https://github.com/zeta4lab/homebrew-tap/wiki/Backup-Restore-Upgrade-and-Troubleshooting-ko)
- [Zeta4G Pantry 플러그인 공식 위키 (한국어)](https://github.com/zeta4lab/zeta4g-plugins/wiki/Home-ko)
- [Zeta4G Base v1.6.0 릴리스 노트](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.6.0)
- [zeta4lab/homebrew-tap README 및 Formula (`Formula/zeta4g.rb`)](https://github.com/zeta4lab/homebrew-tap/blob/main/Formula/zeta4g.rb)
- [Zeta4G Base Edition 설치와 구독 안내 (한국어)](https://license.zeta4.net/base/ko/)
- [Zeta4G Registered Use License 1.3 전문](https://github.com/zeta4lab/homebrew-tap/blob/main/licenses/Registered-Use-1.3.txt)
- [Zeta4G 서버 이용 약관 페이지](https://license.zeta4.net/terms)
- [Zeta4G 등록 개인정보 안내 페이지](https://license.zeta4.net/privacy)
- [zeta4g-driver 0.2.0 — crates.io](https://crates.io/crates/zeta4g-driver/0.2.0)

---

이 글은 공개 출처를 바탕으로 AI가 자동 생성한 초안을 검토해 발행했으며, 중요한 판단 전에는 연결된 원문을 확인해야 합니다.
