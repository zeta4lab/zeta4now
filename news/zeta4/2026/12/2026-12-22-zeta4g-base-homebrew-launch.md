---
title: "brew install 한 줄로 여는 Rust 그래프 DB: Zeta4G Base Homebrew 공개와 v1.6.0 업데이트"
slug: 2026-12-22-zeta4g-base-homebrew-launch
topic: zeta4
published_at: 2026-12-22T09:00:00+09:00
updated_at: 2026-12-26T13:30:00+09:00
summary: "제타포랩의 단일 노드 Rust 그래프 데이터베이스 Zeta4G Base가 공식 Homebrew Tap을 통해 v1.3.0 초기 공개에 이어 2026년 12월 26일 v1.6.0까지 업데이트됐다. 5개 네이티브 바이너리 구성과 v1.3.0~v1.6.0 변화, v1.3.0 기준 openCypher TCK 검증 근거, 카드 없는 365일 무료 체험, Base 전용 공개 범위, Codex·Claude Code용 Pantry 0.3.0-beta.12와 공식 위키까지 커버스토리로 정리했다."
tags:
  - Zeta4G
  - Homebrew
  - Rust
  - 그래프데이터베이스
  - GraphRAG
  - MCP
  - openCypher
generated_by: gemini
model: gemini-4-neon-high
series:
  slug: zeta4g-base-launch
  part: 1
  label: "커버스토리 · 1부"
  in_feed: true
---

# brew install 한 줄로 여는 Rust 그래프 DB: Zeta4G Base Homebrew 공개와 v1.6.0 업데이트

## 한눈에 보는 Zeta4G Base Homebrew 공개와 최신 v1.6.0

제타포랩(Zeta4Lab)이 Rust로 개발한 단일 노드 그래프 데이터베이스 `Zeta4G Base` 에디션을 공식 Homebrew Tap([`zeta4lab/homebrew-tap`](https://github.com/zeta4lab/homebrew-tap))을 통해 배포하고 있다. 이 특집 시리즈가 처음 발행된 2026년 12월 22일 기준 공개판은 12월 21일 배포된 다중 플랫폼 초기 릴리스 [v1.3.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.0)이었으며, 이후 보안·정확성 패치와 다중 기기 개인 메모리 확장 릴리스를 거쳐 2026년 12월 26일 현재 최신 공개판은 [v1.6.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.6.0)이다. Apple Silicon macOS, Linux ARM64, Linux x86_64 환경에서 `brew install zeta4lab/tap/zeta4g` 명령 한 줄로 서버(`zeta4gd`), 통합 CLI(`z4g`), MCP 브리지(`zeta4g-mcp`), RAG/GraphRAG 인덱서(`zeta4g-index`), 선택 실행형 원격 OAuth 인가 서버(`zeta4g-auth`)까지 다섯 개의 네이티브 바이너리를 한 번에 설치할 수 있다.

Zeta4 Now 역시 제타포랩이 운영하는 미디어이며, 이 기사는 공개 저장소의 릴리스 노트·서명 매니페스트·Formula·공식 위키 및 약관 원문에서 확인되는 사실만 정리했다. 현재 Homebrew Tap을 통해 공개 배포되는 대상은 단일 노드 `Base` 에디션 전용이며, `HA`와 `GX` 클러스터 에디션은 공개 출시되지 않았다. 세부 설치·운영·트러블슈팅 가이드는 [Zeta4G Homebrew Tap 공식 위키(한국어)](https://github.com/zeta4lab/homebrew-tap/wiki/Home-ko)와 [Zeta4G Pantry 공식 위키(한국어)](https://github.com/zeta4lab/zeta4g-plugins/wiki/Home-ko)에 별도로 정리돼 있다.

![Zeta4G Base가 하나의 중심 그래프 코어와 다섯 개 네이티브 도구 모듈을 Apple Silicon 및 Linux 개발 워크스테이션에 연결하는 구성을 시각화한 아이소메트릭 일러스트](./2026-12-22-zeta4g-base-homebrew-launch/hero-launch.webp)

*사진: Zeta4 Now 제작(AI 생성 이미지) · 출처: https://now.zeta4.net · 라이선스: Zeta4 Now 자체 제작*

| 항목 | Zeta4G Base 공개 사양 (2026-12-26 기준 최신 `v1.6.0`) |
|---|---|
| 배포 경로 | 공식 Homebrew Tap 전용 (`brew install zeta4lab/tap/zeta4g`) |
| 지원 플랫폼 | macOS Apple Silicon(ARM64), Linux ARM64, Linux x86_64 (Intel Mac 미지원) |
| 포함 바이너리(5종) | `zeta4gd`(Base 서버), `z4g`(통합 CLI), `zeta4g-mcp`(MCP 브리지), `zeta4g-index`(RAG/GraphRAG 인덱서), `zeta4g-auth`(선택형 원격 OAuth 서버, `v1.2.0`부터 포함·자동 실행 안 함) |
| 핵심 기능 | 속성 그래프 + OpenCypher(HTTP `9044`·Bolt `9045`) + gRPC(`9046`) + DB별·공용 온톨로지 + 단일 MVCC 스냅샷 BM25 전문·HNSW 벡터 파생 색인 |
| 표준 검증 근거 | 초기 다중 플랫폼 공개판 `v1.3.0`(2026-12-21) 릴리스 노트 기준 Linux ARM64 패키지가 공식 openCypher TCK strict 모드 3,897개 시나리오·프로토콜 검증을 통과했고 전 플랫폼 `1.2.1 → 1.3.0` 업그레이드 검증 완료 (`v1.6.0` 노트에는 별도 TCK 재집계 미기재) |
| 체험·라이선스 | `Registered Use License 1.3`, 카드 없는 365일 무료 체험(Polar), 선택 구독 기기당 월 7,000원 또는 US$5, 만료 후 복구 모드(읽기·백업·내보내기) 제공 |
| 에디션 공개 범위 | 단일 노드 `Base`만 Homebrew로 공개 (`HA`·`GX` 클러스터 에디션 미출시) |
| 에이전트·드라이버 생태계 | [`zeta4lab/zeta4g-plugins`](https://github.com/zeta4lab/zeta4g-plugins)의 `Zeta4G Pantry`(`0.3.0-beta.12`, Codex CLI·Claude Code 지원), Rust Bolt 드라이버 [`zeta4g-driver`](https://github.com/zeta4lab/zeta4g-driver) `0.2.0`(Base `1.5.0` Linux ARM64 기준 실측) |
| 공식 상세 문서 | [Base 공식 위키(한국어)](https://github.com/zeta4lab/homebrew-tap/wiki/Home-ko) · [Pantry 공식 위키(한국어)](https://github.com/zeta4lab/zeta4g-plugins/wiki/Home-ko) |

## 1분 쇼츠로 보는 Zeta4G 공식 소개

제타포랩 공식 유튜브 채널([`@zeta4lab`](https://www.youtube.com/@zeta4lab))에는 어제 코딩 에이전트와 정한 결정을 다음 세션에서 다시 설명하지 않고 로컬 그래프 데이터베이스에 기억해 두는 흐름과 Homebrew 설치, 카드 없는 365일 무료 체험을 1분 안에 요약한 한국어·영어 공식 소개 쇼츠가 올라와 있다. 글로벌 독자용 [영문 소개 쇼츠(`Still re-explaining yesterday's decisions?`)](https://www.youtube.com/shorts/DUCXGlKG7cA)도 같은 채널에서 확인할 수 있다.

[어제 정한 걸 오늘 또 설명하나요? | Zeta4G #Shorts — Zeta4Lab 공식 유튜브](https://www.youtube.com/shorts/eHxZfTOZGOA)

## 5개 네이티브 바이너리 구성과 v1.3.0에서 v1.6.0까지의 변화

RAG(검색 증강 생성)와 GraphRAG, AI 코딩 에이전트용 장기 기억을 개발자 로컬 머신이나 자체 서버에 구축할 때 흔한 부담은 그래프 데이터베이스, 전문 검색, 벡터 색인, 문서 수집기, MCP 게이트웨이를 서로 다른 런타임으로 조합해야 한다는 점이다. [`Formula/zeta4g.rb`](https://github.com/zeta4lab/homebrew-tap/blob/main/Formula/zeta4g.rb)를 보면 Zeta4G Base는 이 구성을 JVM이나 별도 외부 런타임이 필요 없는 5개 네이티브 Rust 바이너리로 묶어 배포한다. 압축 아카이브(`.tar.gz`) 5종 합계 크기는 최신 `v1.6.0` 기준 macOS ARM64 31.51 MiB, Linux ARM64 33.52 MiB, Linux x86_64 36.09 MiB다(초기 공개판 `v1.3.0` 기준은 각각 31.03 MiB, 33.01 MiB, 35.53 MiB).

```mermaid
flowchart LR
  Brew["Homebrew Tap\nzeta4lab/tap/zeta4g"] --> Bin1["zeta4gd\n단일 노드 그래프·전문·벡터 서버"]
  Brew --> Bin2["z4g\n통합 CLI · Cypher 셸 · 등록·관리"]
  Brew --> Bin3["zeta4g-index\n문서 수집 · 청킹 · GraphRAG 인덱서"]
  Brew --> Bin4["zeta4g-mcp\nMCP 브리지 (stdio · HTTPS)"]
  Brew --> Bin5["zeta4g-auth\n선택형 원격 OAuth 인가 서버"]
  Bin2 -->|"Bolt / gRPC / HTTP"| Bin1
  Bin3 -->|"gRPC 적재"| Bin1
  Bin4 -->|"HTTP / mTLS"| Bin1
  Bin5 -.->|"RFC 7662 토큰 검증"| Bin4
```

2026년 12월 21일 `v1.3.0` 다중 플랫폼 공개 이후 12월 26일 `v1.6.0`까지 이어진 공개 릴리스 흐름은 보안 강화와 다중 기기 개인 메모리 연동에 집중됐다.

- **[v1.3.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.0) (2026-12-21)**: 3개 지원 플랫폼 모두에서 `1.2.1`로부터의 네이티브 설치·업그레이드 검증을 마친 초기 다중 플랫폼 공개판으로, Linux ARM64 패키지가 공식 openCypher TCK strict 모드 3,897개 시나리오와 프로토콜 검증에 결부됐다.
- **[v1.3.1](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.1) (2026-12-23)**: 보안·정확성 패치로 `LOAD CSV`를 `core.toml`의 `[import] directory` 설정 및 `ingest.write` 권한 부여 전까지 기본 비활성화했고, `query.max_result_size`(기본 100,000행) 초과 결과를 묵시적 절단 대신 `CY-EXEC-004` 오류와 트랜잭션 롤백으로 처리하도록 변경했다(스트리밍 가능한 읽기 쿼리의 HTTP `/query/stream`·Bolt 경로 제외). 비기본 DB 백업 복원(`z4g admin restore --replace-database-id`)과 재시작 후 권한 유지, `zeta4g-index git --allow-ssh` 및 `git2 0.22.0`(`RUSTSEC-2026-0706` 해결)도 반영됐다.
- **[v1.3.2](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.2) (2026-12-24)**: 선택형 `zeta4g-auth`에서 토큰 갱신 시 선택적 `resource` 파라미터 생략을 허용하고(최초 승인 리소스 유지), Apple Silicon macOS(macOS 15·27 테스트)에서 발생하던 `database is locked` 기동 오류를 수정했다.
- **[v1.3.3](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.3) (2026-12-24)**: `--no-auth`로 시작한 DB에서도 같은 `local-test` 프로필 안에서 일회용 부트스트랩 자격으로 인증을 켤 수 있게 수정했으며, `local-test` 저장소는 제자리에서 `production`으로 전환할 수 없으므로 JSON 스냅샷 내보내기·가져오기가 필요하다는 제약도 명시했다.
- **[v1.4.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.4.0) (2026-12-25)**: 계정 단위 개인 메모리 자동 저장(`zeta4g-auth`·`zeta4g-mcp` 동반 업그레이드, Pantry `0.3.0-beta.10` 이상 연동)을 도입했다. 기본값은 꺼짐이며 브라우저 계정 설정에서 켜거나 프로젝트별 제외·철회가 가능하고, 동일 개인 프로젝트의 동시 정규화 요약 중복 제출을 원본 기록 1건과 원래 세션으로 통합한다.
- **[v1.5.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.5.0) (2026-12-25)**: 계정 단위 개인 GitHub 저장소 연결(Pantry `0.3.0-beta.11` 이상 연동)을 추가해, 한 번 기존 개인 프로젝트에 연결한 저장소를 다른 기기의 Codex와 Claude Code에서도 검증된 클론·worktree로 인식하게 했다.
- **[v1.6.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.6.0) (2026-12-26)**: 계정 단위 개인 폴더·GitHub 소유자 규칙(Pantry `0.3.0-beta.12` 연동)을 추가했다. 홈 기준 폴더와 GitHub 소유자 쌍·제외 규칙을 계정에 한 번 승인하면 두 클라이언트가 GitHub 조회 전 로컬에서 먼저 대조하며, 공식 위키에서는 DB별 온톨로지 범위(`--database`)와 Base 대용량 RAG 적재 한도도 함께 문서화됐다.

## openCypher TCK 역사적 검증 근거, 드라이버 생태계와 서명된 공급망 자산

데이터베이스 도입 시 중요한 질의 표준 검증과 공급망 무결성은 릴리스별 근거를 정확히 구분해 봐야 한다. 공식 [openCypher](https://opencypher.org/) TCK(Technology Compatibility Kit) strict 모드 3,897개 시나리오 전원 통과와 프로토콜 검증 기록은 초기 공개판 **`v1.3.0` 릴리스 노트의 Linux ARM64 패키지**에 명시된 검증 근거이며, 이후 패치 및 기능 릴리스(`v1.3.1`~`v1.6.0`) 노트에는 별도의 TCK 재집계 수치가 기재돼 있지 않다.

프로토콜 호환성 측면에서 `zeta4gd`는 HTTP/HTTPS(`9044`), Bolt `4.4` 및 `5.0`–`5.4`(`9045`), gRPC(`9046`)를 지원해 Python(`neo4j`)·Node.js(`neo4j-driver`) 표준 Bolt 드라이버로 직접 연결할 수 있다. Rust 애플리케이션용 별도 Apache-2.0 드라이버인 [`zeta4lab/zeta4g-driver`](https://github.com/zeta4lab/zeta4g-driver) `v0.2.0`도 2026년 12월 26일 [crates.io](https://crates.io/crates/zeta4g-driver/0.2.0)에 공개됐는데, 이 드라이버의 실제 연동 테스트(기본 테스트 302개 + 라이브 통합 테스트 21개)는 공식 Linux ARM64 **Base `1.5.0`** 기준 실측이며 Base `1.6.0` 전체 호환성 검증을 주장하지 않는다. 한편 과거 클라이언트 CLI와 프로토콜 계약을 담았던 [`zeta4lab/zeta4g-tools`](https://github.com/zeta4lab/zeta4g-tools) 저장소는 `0.30.0` 역사적 스냅샷으로 보존(archived)돼 더 이상 유지되지 않으며, 현재 지원되는 `z4g` CLI 바이너리는 `zeta4lab/homebrew-tap`에서 배포된다.

공급망 무결성 자산은 최신 `v1.6.0` 릴리스에서도 동일하게 제공된다. 플랫폼별 바이너리 아카이브와 함께 SHA-256 체크섬(`checksums-1.6.0.sha256`), 서명된 릴리스 매니페스트(`release-manifest.json`, `release-manifest.signature`), 고정 검증 공개키(`production-release-signing-v2.pub`), CycloneDX SBOM(`zeta4g-1.6.0-sbom.cdx.json`), 라이선스 BOM(`zeta4g-1.6.0-license-bom.json`), 제3자 고지서(`zeta4g-1.6.0-NOTICE`)가 함께 게시되며, Homebrew Formula는 서명된 릴리스 매니페스트에서 자동 생성돼 고정 공개키로 검증된다.

## 카드 없는 365일 무료 체험과 복구 모드

Zeta4G Base는 `Registered Use License 1.3`을 적용한다. [`license.zeta4.net` 한국어 안내](https://license.zeta4.net/base/ko/)와 [약관 원문](https://github.com/zeta4lab/homebrew-tap/blob/main/licenses/Registered-Use-1.3.txt)에 따르면, 사용자는 `z4g setup`으로 이메일 인증만 마치면 결제 카드 정보를 입력하지 않고도 기기 1대당 365일 동안 무료로 체험할 수 있으며, 결제 수단을 등록하지 않으면 기간 종료 시 자동 청구되지 않는다.

유료 이용을 선택할 때만 기기 1대당 월 7,000원 또는 US$5(등록 시 선택한 통화로 고정, Polar 결제)로 구독할 수 있다. 무료 체험과 유료 이용권이 모두 만료된 뒤에도 복구 모드(recovery mode)에서 기존 데이터를 읽고 백업·내보내기할 수 있으며, 라이선스 발급·갱신 과정에서 데이터베이스 내용, 질의, 문서, 상시 사용 텔레메트리는 전송되지 않는다. 개인 또는 소속 조직 내부 용도로 직접 통제하는 로컬·원격·클라우드 서버에서 실행할 수 있고, 제3자에게 유·무료 SaaS·호스팅·관리형 서비스로 제공할 때만 별도 서면 허가가 필요하다.

## Base 전용 공개 범위, Pantry 생태계와 공식 위키 안내

2026년 12월 26일 현재 Homebrew Tap으로 공개 배포되는 제품은 단일 노드 **`Base` 에디션뿐**이다. `HA`와 `GX` 클러스터 에디션은 공개 출시되지 않았으며, 공식 위키에서도 공개 배포 대상이 아님을 명시하고 있다.

AI 코딩 에이전트 연동에서는 **범용 MCP 클라이언트 연결**과 **Pantry 플러그인 지원 클라이언트**를 구분해 이해해야 한다. Zeta4G Base에 포함된 `zeta4g-mcp`는 표준 MCP 브리지(로컬 stdio 또는 원격 HTTPS `/oauth/mcp`)로서 Codex, Claude Code, Google Antigravity 등 MCP를 지원하는 일반 클라이언트와 연결할 수 있다. 반면 [`zeta4lab/zeta4g-plugins`](https://github.com/zeta4lab/zeta4g-plugins)에서 배포하는 프로젝트 범위 체크포인트·장기 기억 플러그인 `Zeta4G Pantry`(`0.3.0-beta.12`)는 **Codex CLI**([`v0.3.0-beta.12`](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/v0.3.0-beta.12))와 **Claude Code**([`zeta4g-pantry--v0.3.0-beta.12`](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/zeta4g-pantry--v0.3.0-beta.12)) 두 클라이언트만 공식 지원하며, ChatGPT나 Antigravity(`agy`) 플러그인은 아니다.

이어지는 2부에서는 Base `v1.6.0`의 통합 아키텍처·패키지 크기·드라이버 호환성 및 공개 범위를, 3부에서는 기존 운영 홈을 건드리지 않는 안전한 테스트 홈 빠른 시작·라이선스·GraphRAG 인덱싱 절차를, 4부에서는 Codex와 Claude Code를 지원하는 Pantry `0.3.0-beta.12`의 계정 승인·자동 저장·프롬프트 정리 구조를 상세히 다룬다. 실무 적용 시 필요한 전체 명령어와 오류 진단은 [Zeta4G Homebrew Tap 공식 위키(한국어)](https://github.com/zeta4lab/homebrew-tap/wiki/Home-ko) 및 [Zeta4G Pantry 공식 위키(한국어)](https://github.com/zeta4lab/zeta4g-plugins/wiki/Home-ko)에서 바로 참조할 수 있다.

## 자료 참고 및 한계

- 이 기사는 2026년 12월 26일 기준 공개 릴리스(`zeta4lab/homebrew-tap` `v1.3.0`~`v1.6.0`, `zeta4lab/zeta4g-plugins` `0.3.0-beta.12`, `zeta4lab/zeta4g-driver` `v0.2.0`), `Formula/zeta4g.rb`, 공식 README, Base·Pantry 공개 위키 스냅샷과 `license.zeta4.net` 안내 원문을 바탕으로 작성했다.
- openCypher TCK strict 모드 3,897개 시나리오 통과 기록은 `v1.3.0`(2026-12-21) 릴리스 노트의 Linux ARM64 패키지 기준이며, `v1.6.0` 릴리스 노트에는 별도 TCK 재검증 수치가 공개돼 있지 않다.
- `zeta4g-driver` `0.2.0`의 라이브 통합 검증은 공식 Linux ARM64 Base `1.5.0` 기준이며, Base `1.6.0` 전체 호환성이나 타 플랫폼 검증을 주장하지 않는다.
- `HA`와 `GX` 클러스터 에디션은 공개 출시되지 않았으며, 공개 일정·세부 사양·가격은 공표되지 않았다.

## 갱신 기록

- 2026-12-22: 제타포랩 공식 유튜브 채널(`@zeta4lab`)의 한국어·영문 Zeta4G 소개 쇼츠 영상과 재생 카드를 추가
- 2026-12-26: Zeta4G Base `v1.6.0`(v1.3.1~v1.6.0 릴리스 변화 및 v1.6.0 아카이브 크기), Pantry `0.3.0-beta.12`(Codex·Claude Code), `zeta4g-driver` `0.2.0`(Base 1.5.0 검증 범위), `zeta4g-tools` 보관 상태, Base·Pantry 공식 한국어 위키 링크를 반영하고 `v1.3.0` TCK 검증 기록과 최신 버전을 구분해 갱신

## 출처

- [Zeta4G Homebrew Tap 공식 위키 (한국어)](https://github.com/zeta4lab/homebrew-tap/wiki/Home-ko)
- [Zeta4G Pantry 플러그인 공식 위키 (한국어)](https://github.com/zeta4lab/zeta4g-plugins/wiki/Home-ko)
- [Zeta4G Base v1.6.0 릴리스 노트 및 서명 매니페스트](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.6.0)
- [Zeta4G Base v1.5.0 릴리스 노트](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.5.0)
- [Zeta4G Base v1.4.0 릴리스 노트](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.4.0)
- [Zeta4G Base v1.3.3 릴리스 노트](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.3)
- [Zeta4G Base v1.3.2 릴리스 노트](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.2)
- [Zeta4G Base v1.3.1 릴리스 노트](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.1)
- [Zeta4G Base v1.3.0 릴리스 노트 (초기 다중 플랫폼 공개 · Linux ARM64 TCK 검증 기준)](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.0)
- [zeta4lab/homebrew-tap — GitHub 저장소 및 Formula](https://github.com/zeta4lab/homebrew-tap)
- [Homebrew Formula (`Formula/zeta4g.rb`)](https://github.com/zeta4lab/homebrew-tap/blob/main/Formula/zeta4g.rb)
- [Zeta4G Pantry v0.3.0-beta.12 (Codex 릴리스)](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/v0.3.0-beta.12)
- [Zeta4G Pantry zeta4g-pantry--v0.3.0-beta.12 (Claude Code 릴리스)](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/zeta4g-pantry--v0.3.0-beta.12)
- [Zeta4G Driver v0.2.0 릴리스 노트 (`zeta4lab/zeta4g-driver`)](https://github.com/zeta4lab/zeta4g-driver/releases/tag/v0.2.0)
- [zeta4g-driver 0.2.0 — crates.io](https://crates.io/crates/zeta4g-driver/0.2.0)
- [zeta4lab/zeta4g-tools — 보관(archived)된 0.30.0 역사적 스냅샷](https://github.com/zeta4lab/zeta4g-tools)
- [Zeta4G Base Edition 설치와 구독 안내 (한국어)](https://license.zeta4.net/base/ko/)
- [Zeta4G Registered Use License 1.3 전문](https://github.com/zeta4lab/homebrew-tap/blob/main/licenses/Registered-Use-1.3.txt)
- [어제 정한 걸 오늘 또 설명하나요? | Zeta4G #Shorts — Zeta4Lab 공식 유튜브](https://www.youtube.com/shorts/eHxZfTOZGOA)
- [Still re-explaining yesterday's decisions? | Zeta4G #Shorts — Zeta4Lab 공식 유튜브](https://www.youtube.com/shorts/DUCXGlKG7cA)
- [Zeta4Lab 공식 YouTube 채널 (`@zeta4lab`)](https://www.youtube.com/@zeta4lab)
- [Zeta4Lab 공식 홈페이지](https://zeta4.net)

---

이 글은 공개 출처를 바탕으로 AI가 자동 생성한 초안을 검토해 발행했으며, 중요한 판단 전에는 연결된 원문을 확인해야 합니다.
