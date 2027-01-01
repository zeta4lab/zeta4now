---
title: "Zeta4G Base v1.11.0에서 그래프·전문·벡터 검색이 같은 시점을 보는 법"
slug: 2026-12-22-zeta4g-base-architecture-and-roadmap
topic: zeta4
published_at: 2026-12-22T09:05:00+09:00
updated_at: 2027-01-01T17:32:53+09:00
summary: "한 트랜잭션에서 방금 고친 문서는 언제 검색에 나타날까. Base v1.11.0의 조회와 시간 초과 처리, 다섯 패키지의 실제 압축 크기, 온톨로지 2.2.0의 변화를 살펴본다."
tags:
  - Zeta4G
  - 아키텍처
  - GraphRAG
  - OpenCypher
  - HNSW
  - BM25
  - MCP
  - Bolt
generated_by: codex
model: gpt-6
series:
  slug: zeta4g-base-launch
  part: 2
  label: "2부 · 아키텍처·로드맵"
  in_feed: false
---

# Zeta4G Base v1.11.0에서 그래프·전문·벡터 검색이 같은 시점을 보는 법

## 문서를 고치고 바로 검색한다면

색인에 이미 들어간 문서의 제목을 바꾼 다음 같은 트랜잭션에서 새 제목을 검색해 보자. [Base v1.9.1](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.9.1)부터 전문·벡터 검색은 앞선 변경을 반영해 후보를 고른다. 다른 세션에서는 커밋된 내용이 보인다. 검색용 임시 색인에 필요한 메모리를 확보하지 못하면 `GR-MEM-001`을 반환할 수 있다.

질의 시간 제한에는 경계가 있다. 커밋 전에 제한을 넘기면 대기 중인 쓰기를 롤백한다. 이미 시작한 커밋은 제한 시간이 지나도 끝날 수 있다. 따라서 응답을 받지 못한 쓰기를 다시 보내기 전에 적용 여부를 먼저 확인해야 한다.

Zeta4G Base `v1.11.0`은 이 흐름을 단일 노드 Rust 서버(`zeta4gd`) 안에서 통합해 다룬다. [Zeta4G Homebrew Tap 공식 위키(한국어)](https://github.com/zeta4lab/homebrew-tap/wiki/Home-ko)에 따르면 `zeta4gd`는 속성 그래프, OpenCypher(HTTP `9044`·Bolt `9045`), gRPC 관리(`9046`), DB별·공용 온톨로지, 그리고 **단일 MVCC 스냅샷 아래에서 조회되는 파생 BM25 전문 색인 및 HNSW 벡터 색인**을 함께 제공한다. 검색 중 소스가 교체·삭제돼도 원문 청크와 색인 결과의 일관성이 유지되며, 외부 캐시를 둘 때는 각 DB·색인별로 `(generation, database_revision)` 쌍을 함께 대조해 증분 갱신을 감지할 수 있다.

| 계층 | 구성 요소 | 주요 역할 |
|---|---|---|
| 데이터베이스 서버 | `zeta4gd` (Base `1.11.0`) | 속성 그래프, 단일 MVCC 스냅샷 파생 BM25 전문·HNSW 벡터 색인, DB별·공용 온톨로지, HTTP/HTTPS(`9044`)·Bolt(`9045`)·gRPC(`9046`) 제공 |
| 문서 인덱싱 | `zeta4g-index` | 파일·디렉터리·URL·Git(`--allow-ssh` 포함)·S3 수집, 청킹, 임베딩, `simple` RAG·`graphrag` 추출 후 gRPC 적재 |
| 에이전트 연동 | `zeta4g-mcp` · `zeta4g-auth` | 로컬 stdio 또는 원격 HTTPS(`/oauth/mcp`) MCP 브리지, 일반 그래프·RAG 도구 또는 메모리 전용 모드, 선택 실행형 원격 OAuth 인가 서버(RFC 7662 인트로스펙션) |
| 통합 클라이언트 | `z4g` (`homebrew-tap` 배포) | 등록(`setup`), 서버 관리, Bolt Cypher `shell`, gRPC `admin`, DB `auth`, `ontology`, `search`, 원격 `memory` CLI |

## 문서 적재와 질의의 경계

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

  subgraph Core["zeta4gd Base 1.11.0 단일 노드 서버"]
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

Base v1.11.0에서는 읽기만 끝낸 트랜잭션의 시각 정보를 회수한다. 반면 같은 트랜잭션 안에서 노드를 만들었다가 지우면 최종 노드 수는 그대로여도 실제 쓰기가 있었으므로 버전 이력을 보존한다.

준비 상태를 확인할 때는 한 스냅샷에서 노드 감사 기록을 한 건씩 읽고 마지막 값과 대조한다. 동시에 다른 요청이 추가한 기록 때문에 정상 저널을 손상으로 잘못 판단하는 일을 막는다.

- **Base `1.11.0` 대용량 RAG 적재 한도**([CLI·검색·인덱서 위키](https://github.com/zeta4lab/homebrew-tap/wiki/CLI-Graph-Ontology-Search-and-Index-ko)): `simple` RAG 세션은 인코딩된 고유 배치 및 논리 DB 디렉터리 내 익명 임시 파일 기준 최대 **128 MiB**, `graphrag` 세션은 세션당 최대 **32 MiB**까지 지원한다. 서비스당 동시 적재 세션은 최대 2개(Base RAG 임시 공간 합계 256 MiB), 배치당 최대 3 MiB, 배치 수 최대 32,768개, 유형당 레코드 최대 65,536건이며, 활동이 없으면 15분 뒤 유휴 세션이 만료된다.
- **질의·가져오기 안전 가드(`v1.3.1` 반영)**: `LOAD CSV`는 `core.toml`의 `[import] directory`를 지정하고 `ingest.write` 권한을 부여하기 전까지 기본 꺼져 있다. 또한 `query.max_result_size`(기본 100,000행)를 초과하는 일반 질의는 결과를 묵시적으로 자르지 않고 `CY-EXEC-004` 오류와 함께 트랜잭션 전체를 롤백한다(스트리밍 가능한 읽기 쿼리의 HTTP `/query/stream` 및 Bolt 경로 제외).

## 플랫폼별로 실제 내려받는 크기

아래 그림은 첫 특집에 실린 v1.3.0의 기록이다. 그 아래 표는 [v1.11.0의 서명된 배포 명세](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.11.0)와 실제로 내려받은 다섯 압축 파일의 크기를 대조한 결과다.

![Zeta4G Base v1.3.0 플랫폼별 5개 네이티브 Rust 바이너리 압축 아카이브 크기를 비교한 가로 누적 막대 차트](./2026-12-22-zeta4g-base-architecture-and-roadmap/v130-package-footprint-ko.webp)

*사진: Zeta4 Now 제작(GitHub release-manifest.json 기반 자체 차트) · 출처: https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.0 · 라이선스: Zeta4 Now 자체 제작*

| v1.11.0 압축 파일 | macOS ARM64 | Linux ARM64 | Linux x86_64 |
| --- | ---: | ---: | ---: |
| `zeta4gd` | 12.94 MiB | 13.56 MiB | 14.71 MiB |
| `zeta4g-index` | 6.19 MiB | 7.12 MiB | 7.56 MiB |
| `z4g` | 4.58 MiB | 4.72 MiB | 5.06 MiB |
| `zeta4g-mcp` | 4.53 MiB | 4.69 MiB | 5.11 MiB |
| `zeta4g-auth` | 3.43 MiB | 3.59 MiB | 3.83 MiB |
| **합계** | 31.67 MiB | 33.68 MiB | 36.27 MiB |

파일별 바이트 수를 1,048,576으로 나누고 소수점 둘째 자리까지 표시했다. 합계는 원래 바이트 수를 먼저 더했다. 이 수치로 설치 후 디스크 사용량이나 실행 중 메모리 사용량을 추산할 수는 없다.

## Bolt 드라이버 생태계와 Rust `zeta4g-driver` 0.2.0의 검증 경계

`zeta4gd`는 Bolt `4.4`와 `5.0`–`5.4`(`HELLO`, `LOGON`, `LOGOFF`, `TELEMETRY`, `ROUTE`)를 지원하므로 표준 Python(`neo4j`) 및 Node.js(`neo4j-driver`) 드라이버로 직접 접속할 수 있다. Rust 애플리케이션을 위해서는 Apache-2.0 라이선스의 별도 드라이버 [`zeta4lab/zeta4g-driver`](https://github.com/zeta4lab/zeta4g-driver) `v0.2.0`이 [crates.io](https://crates.io/crates/zeta4g-driver/0.2.0)에 공개됐다(`zeta4g-driver = "0.2"`, 선언 최소 Rust 버전 1.85, 테스트 환경 Linux ARM64 Rust 1.99.1).

`zeta4g-driver 0.2.0`은 기존 `0.1.3`의 핸드셰이크 거절 문제를 해결해 Bolt `4.0`–`4.4` 및 `5.0`–`5.4`(5.1 이후 분리된 `HELLO`/`LOGON` 포함) 협상을 지원하고, `bolt+s://`에서 인증서 체인과 호스트 이름 검증을 강제하며(시스템 CA 또는 사용자 지정 CA), 연결 풀·트랜잭션 생명주기를 보강했다. 다만 기본 포트 생략 시 레거시 `7687`이 사용되므로 Base의 기본 Bolt 포트 **`9045`를 명시**해야 한다.

특히 호환성 근거의 경계를 정확히 구분할 필요가 있다. `zeta4g-driver 0.2.0` 릴리스 노트에 기록된 **기본 테스트 302개 + 라이브 통합 테스트 21개 통과 결과는 공식 Linux ARM64 Base `1.5.0` 및 동반 CLI 기준 실측**이며, Base `1.11.0` 전체 호환성 검증이나 타 플랫폼·최소 Rust 툴체인·일반 Bolt 4.x/5.x 전체 준수·클러스터 라우팅을 주장하지 않는다. 한편 과거 클라이언트 CLI와 프로토콜 계약을 공개했던 [`zeta4lab/zeta4g-tools`](https://github.com/zeta4lab/zeta4g-tools)는 `0.30.0` 역사적 스냅샷으로 보관(archived)돼 더 이상 유지되지 않으며, 현재 지원되는 `z4g` CLI는 `zeta4lab/homebrew-tap`을 통해 배포된다.

## Base의 메모리 연결 방식

2027년 1월 1일 현재 공개 채널로 배포되는 Zeta4G 서버는 **Homebrew Tap의 단일 노드 `Base` 에디션뿐**이다. `HA`와 `GX` 클러스터 에디션은 공개 출시되지 않았으며, 공식 저장소와 위키에도 클러스터 에디션의 세부 사양·벤치마크·출시 일정·과금 정책은 공개돼 있지 않다.

대신 현재 바로 활용할 수 있는 Base `1.11.0`의 메모리·MCP 운영 구조는 [원격 개인 OAuth 및 메모리 MCP 위키](https://github.com/zeta4lab/homebrew-tap/wiki/Remote-Personal-OAuth-and-Memory-MCP-ko)에 세 가지 모드로 정립돼 있다.

| 배포 모드 | 전송 방식 · 주요 플래그 | 대상 및 핵심 규칙 |
|---|---|---|
| 로컬 stdio 브리지 | `zeta4g-mcp --memory-policy <file>` 또는 `--personal-memory <subject>` | 신뢰하는 단일 장비에서 로컬 Base에 연결. 인바운드 MCP 포트 불필요, `production`에서는 `zeta4gd`와 mTLS 연동 |
| 원격 개인 OAuth | `zeta4g-mcp --memory-accounts <file>` (`/oauth/mcp`) + 별도 OAuth 발급자(`zeta4g-auth` 등) | 한 소유자가 여러 기기와 Codex·Claude Code·`z4g memory`에서 사용. 개인 기억은 소유자 `subject`별로 격리(`personal: true`), 폴더·저장소·자동 저장을 브라우저에서 명시 승인 |
| 별도 구성 공유·조직 사용 | `/mcp` 다중 계정 Bearer(`credentials`) 또는 `connections.json` 공유 OAuth(선택적 `shared_groups`) | 운영자가 명시적으로 프로젝트 권한을 부여한 개별 사용자 대상. 자동 권한 부여나 프로젝트 자동 생성 없음, 개인 계정은 `shared_groups` 편입 불가 |

## 데이터베이스별 온톨로지와 작업 단계

Base는 공용 온톨로지와 **DB별 온톨로지**를 모두 지원한다. 이 범위 구분은 이미 [v1.6.0 특집 자료](https://github.com/zeta4lab/zeta4now/pull/257)에 문서화됐으며, v1.11.0에서 작업 기록 기능과 함께 추가된 메모리 온톨로지 2.2.0과는 별개다. `z4g ontology --database <name>`(HTTP 요청 시 `x-zeta4g-database` 헤더)로 특정 데이터베이스에만 적용되는 온톨로지를 독립 관리할 수 있으며, 같은 이름의 공용 온톨로지가 있을 때 해당 DB 안에서는 DB별 온톨로지가 우선한다. 예를 들어 `sales`와 `support` 데이터베이스 각각에 `catalog` 온톨로지를 만들어 `sales`에만 `Product` 클래스를 정의하고 Cypher로 `VALIDATE ONTOLOGY FOR :Product` 검증이나 `evolve --dry-run` 사전 점검을 실행해도 두 DB의 모델은 서로 간섭하지 않는다(이 기능을 쓸 때는 `z4g`와 `zeta4gd`를 함께 업그레이드해야 한다).

여기에 더해 AI 에이전트를 위한 내장 `agent-memory` 온톨로지가 제공돼 `decision`, `discovery`, `bugfix`, `constraint`, `preference`, `procedure`, `task`, `episode` 8가지 유형의 기억을 전용 메모리 데이터베이스에 구조화해 저장하고 회상할 수 있다. 이 구조가 4부에서 다룰 `Zeta4G Pantry` (`0.6.2`) 플러그인의 기반이 된다.

내장 `agent-memory` 온톨로지 2.2.0은 작업 과정의 한 단계를 `Step`으로 표현한다. 마지막 번호가 2라면 0, 1, 2가 모두 있어야 완료된다. 2가 먼저 도착해도 무방하다. 0번이 빠진 상태에서 1을 마지막으로 다시 정해 작업을 마칠 수는 없다. 기존 개인 연결은 업그레이드만으로 작업 기록을 보낼 수 없다.

## 자료 참고 및 한계

- `zeta4g-driver 0.2.0`의 라이브 호환성 검증(302개 기본 테스트 + 21개 라이브 통합 테스트)은 공식 Linux ARM64 Base `1.5.0` 기준이며, Base `1.11.0` 전체 호환성 실측이나 타 플랫폼·클러스터 라우팅 보증이 아니다.
- `HA`와 `GX` 클러스터 에디션은 공개 출시되지 않았으며, 공개 문서에 확인되지 않은 내부 저장 엔진 세부 구현이나 미공개 클러스터 사양은 본문에 포함하지 않았다.
- Zeta4G 서버 엔진 소스 코드는 비공개이며, Homebrew Tap 정의(`zeta4lab/homebrew-tap`)와 Rust Bolt 드라이버(`zeta4lab/zeta4g-driver`), 보관된 `0.30.0` 스냅샷(`zeta4lab/zeta4g-tools`)이 Apache-2.0 라이선스다.

## 갱신 기록

- 2026-12-26: Base `v1.6.0` 공개 문서 기준으로 아키텍처·DB별 온톨로지·Base 대용량 RAG 한도·`v1.6.0` 패키지 크기 표·`zeta4g-driver` `0.2.0`(Base `1.5.0` 검증 범위)·`zeta4g-tools` 보관 상태·Base 전용 공개 범위를 반영하고 공식 위키 링크를 추가
- 2027-01-01 · Base v1.11.0의 검색과 감사 검증, 서명 명세의 패키지 크기와 온톨로지 2.2.0을 반영했다.

## 출처

- [Zeta4G Base v1.11.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.11.0)
- [Zeta4G Base v1.10.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.10.0)
- [Zeta4G Base v1.9.1](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.9.1)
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
