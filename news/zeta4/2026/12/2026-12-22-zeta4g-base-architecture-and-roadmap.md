---
title: "단일 MVCC 스냅샷에 담긴 그래프·전문·벡터: Zeta4G Base v1.6.0 구조와 공개 범위"
slug: 2026-12-22-zeta4g-base-architecture-and-roadmap
topic: zeta4
published_at: 2026-12-22T09:05:00+09:00
updated_at: 2026-12-26T13:30:00+09:00
summary: "Zeta4G Base v1.6.0은 속성 그래프, OpenCypher(HTTP·Bolt), gRPC 관리, DB별·공용 온톨로지, 단일 MVCC 스냅샷 기반 BM25 전문·HNSW 벡터 파생 색인을 단일 노드 Rust 서버에 통합한다. 서버·인덱서·MCP·인증 모듈의 역할 분리와 v1.3.0·v1.6.0 패키지 크기 비교, Rust Bolt 드라이버 0.2.0의 Base 1.5.0 실측 범위, 그리고 Base 전용 공개 경계를 정리했다."
tags:
  - Zeta4G
  - 아키텍처
  - GraphRAG
  - OpenCypher
  - HNSW
  - BM25
  - MCP
  - Bolt
generated_by: gemini
model: gemini-4-neon-high
series:
  slug: zeta4g-base-launch
  part: 2
  label: "2부 · 아키텍처·로드맵"
  in_feed: false
---

# 단일 MVCC 스냅샷에 담긴 그래프·전문·벡터: Zeta4G Base v1.6.0 구조와 공개 범위

## 한눈에 보는 Zeta4G Base v1.6.0 통합 구조

RAG(검색 증강 생성)와 GraphRAG 시스템을 운영할 때 자주 부딪히는 병목은 저장소 간 정합성 어긋남이다. 원문 청크, BM25 키워드 색인, HNSW 벡터 색인, 엔터티 그래프가 서로 다른 서버에 흩어져 있으면 문서를 수정하거나 삭제할 때마다 각 색인의 시점이 엇갈리기 쉽다.

Zeta4G Base `v1.6.0`은 이 흐름을 단일 노드 Rust 서버(`zeta4gd`) 안에서 통합해 다룬다. [Zeta4G Homebrew Tap 공식 위키(한국어)](https://github.com/zeta4lab/homebrew-tap/wiki/Home-ko)에 따르면 `zeta4gd`는 속성 그래프, OpenCypher(HTTP `9044`·Bolt `9045`), gRPC 관리(`9046`), DB별·공용 온톨로지, 그리고 **단일 MVCC 스냅샷 아래에서 조회되는 파생 BM25 전문 색인 및 HNSW 벡터 색인**을 함께 제공한다. 검색 중 소스가 교체·삭제돼도 원문 청크와 색인 결과의 일관성이 유지되며, 외부 캐시를 둘 때는 각 DB·색인별로 `(generation, database_revision)` 쌍을 함께 대조해 증분 갱신을 감지할 수 있다.

| 계층 | 구성 요소 | 주요 역할 |
|---|---|---|
| 데이터베이스 서버 | `zeta4gd` (Base `1.6.0`) | 속성 그래프, 단일 MVCC 스냅샷 파생 BM25 전문·HNSW 벡터 색인, DB별·공용 온톨로지, HTTP/HTTPS(`9044`)·Bolt(`9045`)·gRPC(`9046`) 제공 |
| 문서 인덱싱 | `zeta4g-index` | 파일·디렉터리·URL·Git(`--allow-ssh` 포함)·S3 수집, 청킹, 임베딩, `simple` RAG·`graphrag` 추출 후 gRPC 적재 |
| 에이전트 연동 | `zeta4g-mcp` · `zeta4g-auth` | 로컬 stdio 또는 원격 HTTPS(`/oauth/mcp`) MCP 브리지, 일반 그래프·RAG 도구 또는 메모리 전용 모드, 선택 실행형 원격 OAuth 인가 서버(RFC 7662 인트로스펙션) |
| 통합 클라이언트 | `z4g` (`homebrew-tap` 배포) | 등록(`setup`), 서버 관리, Bolt Cypher `shell`, gRPC `admin`, DB `auth`, `ontology`, `search`, 원격 `memory` CLI |

## 서버·인덱서·MCP 경계와 Base v1.6.0 적재·질의 한도

Zeta4G Base 아키텍처의 핵심은 **경계 분리**다. 데이터베이스 서버(`zeta4gd`)는 외부 LLM이나 임베딩 모델 API 키를 받지 않으며, 원본 문서 파일을 직접 읽거나 외부 모델 프로바이더를 호출하지도 않는다. 문서 수집·임베딩·GraphRAG 추출은 독립 바이너리 `zeta4g-index`가 외부에서 수행하고(`config.toml`에서도 키 원문 대신 환경 변수 이름 `credential_env`만 참조하며, 오프라인 기본값 `local`/`local-hash`와 `local-rules` 추출은 API 키 없이 동작), 정리된 적재 페이로드를 gRPC(`9046`)로 서버에 전달한다.

```mermaid
flowchart TB
  subgraph Sources["외부 소스 · 클라이언트"]
    Docs["로컬 문서 · Git · URL · S3"]
    App["앱 · Bolt 드라이버 · z4g CLI"]
    Agent["범용 MCP 클라이언트\n(Codex · Claude Code · Antigravity 등)"]
  end

  subgraph Edge["독립 경계 도구 (Homebrew 기본 포함)"]
    Idx["zeta4g-index\n청킹 · 임베딩 · RAG/GraphRAG 추출"]
    Mcp["zeta4g-mcp\nMCP stdio / HTTPS 게이트웨이"]
    Auth["zeta4g-auth (선택 실행)\nOAuth 2.0 인가 서버"]
  end

  subgraph Core["zeta4gd Base 1.6.0 단일 노드 서버"]
    Proto["HTTP/HTTPS 9044 · Bolt 9045 · gRPC 9046"]
    Graph["속성 그래프 · DB별/공용 온톨로지"]
    Search["단일 MVCC 스냅샷\n파생 BM25 전문 · HNSW 벡터 · 원문 청크"]
  end

  Docs --> Idx
  Idx -->|"gRPC 적재"| Proto
  App -->|"Bolt / HTTP / gRPC"| Proto
  Agent --> Mcp
  Auth -.->|"RFC 7662 토큰 검증"| Mcp
  Mcp -->|"HTTP / mTLS"| Proto
  Proto --> Graph
  Proto --> Search
```

Base `v1.3.1`~`v1.6.0`을 거치며 단일 노드 서버의 안전 경계와 적재 한도도 명확히 문서화됐다.

- **Base `1.6.0` 대용량 RAG 적재 한도**([CLI·검색·인덱서 위키](https://github.com/zeta4lab/homebrew-tap/wiki/CLI-Graph-Ontology-Search-and-Index-ko)): `simple` RAG 세션은 인코딩된 고유 배치 및 논리 DB 디렉터리 내 익명 임시 파일 기준 최대 **128 MiB**, `graphrag` 세션은 세션당 최대 **32 MiB**까지 지원한다. 서비스당 동시 적재 세션은 최대 2개(Base RAG 임시 공간 합계 256 MiB), 배치당 최대 3 MiB, 배치 수 최대 32,768개, 유형당 레코드 최대 65,536건이며, 활동이 없으면 15분 뒤 유휴 세션이 만료된다.
- **질의·가져오기 안전 가드(`v1.3.1` 반영)**: `LOAD CSV`는 `core.toml`의 `[import] directory`를 지정하고 `ingest.write` 권한을 부여하기 전까지 기본 꺼져 있다. 또한 `query.max_result_size`(기본 100,000행)를 초과하는 일반 질의는 결과를 묵시적으로 자르지 않고 `CY-EXEC-004` 오류와 함께 트랜잭션 전체를 롤백한다(스트리밍 가능한 읽기 쿼리의 HTTP `/query/stream` 및 Bolt 경로 제외).

## 31.5~36.1 MiB 네이티브 패키지: v1.3.0 초기 차트와 v1.6.0 최신 크기 비교

Rust 네이티브 실행 파일 기반 패키징의 경량성은 `v1.6.0`에서도 그대로 유지된다. 아래 가로 누적 막대 차트는 이 특집호가 처음 발행됐던 초기 다중 플랫폼 공개판 **`v1.3.0`(2026-12-21)** 기준 5개 아카이브 크기(macOS ARM64 31.03 MiB, Linux ARM64 33.01 MiB, Linux x86_64 35.53 MiB)를 시각화한 것이며, 이어지는 표는 2026년 12월 26일 공개된 최신 **`v1.6.0`** 릴리스 에셋의 정확한 바이트 크기를 MiB로 환산한 최신 수치다.

![Zeta4G Base v1.3.0 플랫폼별 5개 네이티브 Rust 바이너리 압축 아카이브 크기를 비교한 가로 누적 막대 차트](./2026-12-22-zeta4g-base-architecture-and-roadmap/v130-package-footprint-ko.webp)

*사진: Zeta4 Now 제작(GitHub release-manifest.json 기반 자체 차트) · 출처: https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.0 · 라이선스: Zeta4 Now 자체 제작*

| 구성 요소 (`v1.6.0` `.tar.gz` 아카이브) | macOS ARM64 | Linux ARM64 | Linux x86_64 |
|---|---:|---:|---:|
| `zeta4gd` (Base 서버) | 12.89 MiB | 13.51 MiB | 14.66 MiB |
| `zeta4g-index` (RAG/GraphRAG 인덱서) | 6.19 MiB | 7.12 MiB | 7.55 MiB |
| `z4g` (통합 CLI) | 4.55 MiB | 4.70 MiB | 5.03 MiB |
| `zeta4g-mcp` (MCP 브리지) | 4.45 MiB | 4.61 MiB | 5.02 MiB |
| `zeta4g-auth` (선택형 OAuth 서버) | 3.43 MiB | 3.58 MiB | 3.83 MiB |
| 합계(5개 아카이브, `v1.6.0`) | 31.51 MiB | 33.52 MiB | 36.09 MiB |

`v1.3.0`과 비교하면 `v1.4.0`~`v1.6.0`에서 계정 단위 자동 저장·저장소 연결·개인 폴더 검증 기능이 추가된 `zeta4g-mcp`와 `zeta4g-auth`를 중심으로 총량이 약 0.48~0.56 MiB 늘었지만 여전히 전 플랫폼 31.5~36.1 MiB 범위에 머문다. 각 릴리스에는 SHA-256 체크섬, 서명 매니페스트, CycloneDX SBOM(`zeta4g-1.6.0-sbom.cdx.json`), 라이선스 BOM이 동봉된다.

## Bolt 드라이버 생태계와 Rust `zeta4g-driver` 0.2.0의 검증 경계

`zeta4gd`는 Bolt `4.4`와 `5.0`–`5.4`(`HELLO`, `LOGON`, `LOGOFF`, `TELEMETRY`, `ROUTE`)를 지원하므로 표준 Python(`neo4j`) 및 Node.js(`neo4j-driver`) 드라이버로 직접 접속할 수 있다. Rust 애플리케이션을 위해서는 Apache-2.0 라이선스의 별도 드라이버 [`zeta4lab/zeta4g-driver`](https://github.com/zeta4lab/zeta4g-driver) `v0.2.0`이 [crates.io](https://crates.io/crates/zeta4g-driver/0.2.0)에 공개됐다(`zeta4g-driver = "0.2"`, 선언 최소 Rust 버전 1.85, 테스트 환경 Linux ARM64 Rust 1.99.1).

`zeta4g-driver 0.2.0`은 기존 `0.1.3`의 핸드셰이크 거절 문제를 해결해 Bolt `4.0`–`4.4` 및 `5.0`–`5.4`(5.1 이후 분리된 `HELLO`/`LOGON` 포함) 협상을 지원하고, `bolt+s://`에서 인증서 체인과 호스트 이름 검증을 강제하며(시스템 CA 또는 사용자 지정 CA), 연결 풀·트랜잭션 생명주기를 보강했다. 다만 기본 포트 생략 시 레거시 `7687`이 사용되므로 Base의 기본 Bolt 포트 **`9045`를 명시**해야 한다.

특히 호환성 근거의 경계를 정확히 구분할 필요가 있다. `zeta4g-driver 0.2.0` 릴리스 노트에 기록된 **기본 테스트 302개 + 라이브 통합 테스트 21개 통과 결과는 공식 Linux ARM64 Base `1.5.0` 및 동반 CLI 기준 실측**이며, Base `1.6.0` 전체 호환성 검증이나 타 플랫폼·최소 Rust 툴체인·일반 Bolt 4.x/5.x 전체 준수·클러스터 라우팅을 주장하지 않는다. 한편 과거 클라이언트 CLI와 프로토콜 계약을 공개했던 [`zeta4lab/zeta4g-tools`](https://github.com/zeta4lab/zeta4g-tools)는 `0.30.0` 역사적 스냅샷으로 보관(archived)돼 더 이상 유지되지 않으며, 현재 지원되는 `z4g` CLI는 `zeta4lab/homebrew-tap`을 통해 배포된다.

## Base 전용 공개 범위와 3가지 메모리 MCP 배포 모드

2026년 12월 26일 현재 공개 채널로 배포되는 Zeta4G 서버는 **Homebrew Tap의 단일 노드 `Base` 에디션뿐**이다. `HA`와 `GX` 클러스터 에디션은 공개 출시되지 않았으며, 공식 저장소와 위키에도 클러스터 에디션의 세부 사양·벤치마크·출시 일정·과금 정책은 공개돼 있지 않다.

대신 현재 바로 활용할 수 있는 Base `1.6.0`의 메모리·MCP 운영 구조는 [원격 개인 OAuth 및 메모리 MCP 위키](https://github.com/zeta4lab/homebrew-tap/wiki/Remote-Personal-OAuth-and-Memory-MCP-ko)에 세 가지 모드로 정립돼 있다.

| 배포 모드 | 전송 방식 · 주요 플래그 | 대상 및 핵심 규칙 |
|---|---|---|
| 로컬 stdio 브리지 | `zeta4g-mcp --memory-policy <file>` 또는 `--personal-memory <subject>` | 신뢰하는 단일 장비에서 로컬 Base에 연결. 인바운드 MCP 포트 불필요, `production`에서는 `zeta4gd`와 mTLS 연동 |
| 원격 개인 OAuth | `zeta4g-mcp --memory-accounts <file>` (`/oauth/mcp`) + 별도 OAuth 발급자(`zeta4g-auth` 등) | 한 소유자가 여러 기기와 Codex·Claude Code·`z4g memory`에서 사용. 개인 기억은 소유자 `subject`별로 격리(`personal: true`), 폴더·저장소·자동 저장을 브라우저에서 명시 승인 |
| 별도 구성 공유·조직 사용 | `/mcp` 다중 계정 Bearer(`credentials`) 또는 `connections.json` 공유 OAuth(선택적 `shared_groups`) | 운영자가 명시적으로 프로젝트 권한을 부여한 개별 사용자 대상. 자동 권한 부여나 프로젝트 자동 생성 없음, 개인 계정은 `shared_groups` 편입 불가 |

## DB별 온톨로지 범위(`1.6.0`)와 내장 에이전트 메모리 온톨로지

Base `1.6.0` 위키에서 돋보이는 기능 중 하나는 **DB별 온톨로지 범위 분리**다. 기존 온톨로지가 공용(시스템) 범위에 저장됐다면, Base `1.6.0`에서는 `z4g ontology --database <name>`(HTTP 요청 시 `x-zeta4g-database` 헤더)로 특정 데이터베이스에만 적용되는 온톨로지를 독립 관리할 수 있으며, 같은 이름의 공용 온톨로지가 있을 때 해당 DB 안에서는 DB별 온톨로지가 우선한다. 예를 들어 `sales`와 `support` 데이터베이스 각각에 `catalog` 온톨로지를 만들어 `sales`에만 `Product` 클래스를 정의하고 Cypher로 `VALIDATE ONTOLOGY FOR :Product` 검증이나 `evolve --dry-run` 사전 점검을 실행해도 두 DB의 모델은 서로 간섭하지 않는다(이 기능을 쓸 때는 `z4g`와 `zeta4gd`를 함께 업그레이드해야 한다).

여기에 더해 AI 에이전트를 위한 내장 `agent-memory` 온톨로지가 제공돼 `decision`, `discovery`, `bugfix`, `constraint`, `preference`, `procedure`, `task`, `episode` 8가지 유형의 기억을 전용 메모리 데이터베이스에 구조화해 저장하고 회상할 수 있다. 이 구조가 4부에서 다룰 `Zeta4G Pantry` (`0.3.0-beta.12`) 플러그인의 기반이 된다.

## 자료 참고 및 한계

- 본문의 `v1.6.0` 패키지 크기 수치는 `zeta4lab/homebrew-tap` `v1.6.0` 릴리스 에셋의 정확한 바이트 값을 1,048,576으로 나누어 MiB(소수점 둘째 자리 반올림)로 계산했으며, 본문 차트 이미지는 초기 공개판 `v1.3.0` 기준 데이터를 그대로 유지했다.
- `zeta4g-driver 0.2.0`의 라이브 호환성 검증(302개 기본 테스트 + 21개 라이브 통합 테스트)은 공식 Linux ARM64 Base `1.5.0` 기준이며, Base `1.6.0` 전체 호환성 실측이나 타 플랫폼·클러스터 라우팅 보증이 아니다.
- `HA`와 `GX` 클러스터 에디션은 공개 출시되지 않았으며, 공개 문서에 확인되지 않은 내부 저장 엔진 세부 구현이나 미공개 클러스터 사양은 본문에 포함하지 않았다.
- Zeta4G 서버 엔진 소스 코드는 비공개이며, Homebrew Tap 정의(`zeta4lab/homebrew-tap`)와 Rust Bolt 드라이버(`zeta4lab/zeta4g-driver`), 보관된 `0.30.0` 스냅샷(`zeta4lab/zeta4g-tools`)이 Apache-2.0 라이선스다.

## 갱신 기록

- 2026-12-26: Base `v1.6.0` 공개 문서 기준으로 아키텍처·DB별 온톨로지·Base 대용량 RAG 한도·`v1.6.0` 패키지 크기 표·`zeta4g-driver` `0.2.0`(Base `1.5.0` 검증 범위)·`zeta4g-tools` 보관 상태·Base 전용 공개 범위를 반영하고 공식 위키 링크를 추가

## 출처

- [Zeta4G Homebrew Tap 공식 위키 (한국어)](https://github.com/zeta4lab/homebrew-tap/wiki/Home-ko)
- [CLI 그래프·온톨로지·검색·인덱서 — Base 공식 위키 (한국어)](https://github.com/zeta4lab/homebrew-tap/wiki/CLI-Graph-Ontology-Search-and-Index-ko)
- [원격 개인 OAuth 및 메모리 MCP — Base 공식 위키 (한국어)](https://github.com/zeta4lab/homebrew-tap/wiki/Remote-Personal-OAuth-and-Memory-MCP-ko)
- [Zeta4G Pantry 플러그인 공식 위키 (한국어)](https://github.com/zeta4lab/zeta4g-plugins/wiki/Home-ko)
- [Zeta4G Base v1.6.0 릴리스 및 `release-manifest.json`](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.6.0)
- [Zeta4G Base v1.3.1 릴리스 노트](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.1)
- [Zeta4G Base v1.3.0 릴리스 및 초기 패키지 크기 기준](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.0)
- [Zeta4G Driver v0.2.0 릴리스 노트 (`zeta4lab/zeta4g-driver`)](https://github.com/zeta4lab/zeta4g-driver/releases/tag/v0.2.0)
- [zeta4g-driver 0.2.0 — crates.io](https://crates.io/crates/zeta4g-driver/0.2.0)
- [zeta4lab/homebrew-tap README 및 Formula](https://github.com/zeta4lab/homebrew-tap)
- [zeta4lab/zeta4g-tools — 보관(archived)된 0.30.0 역사적 스냅샷](https://github.com/zeta4lab/zeta4g-tools)
- [Zeta4Lab 공식 홈페이지](https://zeta4.net)

---

이 글은 공개 출처를 바탕으로 AI가 자동 생성한 초안을 검토해 발행했으며, 중요한 판단 전에는 연결된 원문을 확인해야 합니다.
