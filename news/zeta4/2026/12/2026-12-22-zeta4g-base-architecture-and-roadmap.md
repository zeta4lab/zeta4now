---
title: "한 트랜잭션에 담긴 그래프·전문·벡터: Zeta4G 엔진 구조와 검증 중인 HA·GX 로드맵"
slug: 2026-12-22-zeta4g-base-architecture-and-roadmap
topic: zeta4
published_at: 2026-12-22T09:05:00+09:00
summary: "Zeta4G는 속성 그래프, Tantivy BM25 전문 색인, HNSW 벡터 색인, 온톨로지를 단일 redb 트랜잭션에 원자적으로 커밋하는 Rust 엔진이다. 서버·인덱서·MCP·인증 모듈의 명확한 역할 분리와 플랫폼별 패키지 크기, 그리고 현재 검증 중인 HA(Raft 클러스터)·GX(분산 Pregel/BSP) 에디션 로드맵을 정리했다."
tags:
  - Zeta4G
  - 아키텍처
  - GraphRAG
  - redb
  - Tantivy
  - HNSW
  - Raft
  - Pregel
generated_by: gemini
model: gemini-4-neon
series:
  slug: zeta4g-base-launch
  part: 2
  label: "2부 · 아키텍처·로드맵"
  in_feed: false
---

# 한 트랜잭션에 담긴 그래프·전문·벡터: Zeta4G 엔진 구조와 검증 중인 HA·GX 로드맵

## 한눈에 보는 Zeta4G 통합 엔진 설계

RAG(검색 증강 생성)와 GraphRAG 시스템을 운영해 본 팀이 가장 자주 겪는 문제는 저장소 간 정합성 깨짐(split-brain)이다. 원문 청크는 관계형 DB나 오브젝트 스토리지에, 키워드 색인은 별도 검색 엔진에, 임베딩 벡터는 전용 벡터 DB에, 엔터티 관계는 그래프 DB에 나눠 두면 문서 하나를 수정하거나 삭제할 때마다 네 곳의 상태가 어긋나기 쉽다.

Zeta4G는 이 문제를 엔진 차원에서 통합해 풀도록 설계된 Rust 그래프 데이터베이스다. 하나의 논리 데이터베이스 안에 속성 그래프(property graph), Tantivy 기반 BM25 전문 색인, HNSW 벡터 색인, 문서 코퍼스 청크, 그리고 온톨로지 스키마를 함께 담고, 이 변경 사항을 단일 임베디드 저장소(`redb`) 트랜잭션 안에서 원자적으로 커밋한다. 2026년 10월 제타포랩이 Apache-2.0으로 공개한 커뮤니티 에디션 [Zeta4j](https://now.zeta4.net/a/2026-11-01-zeta4j-open-source)와 같은 단일 트랜잭션 철학을 공유하면서도, Zeta4G는 프로덕션 RAG/GraphRAG 인덱싱 파이프라인, MCP 브리지, 에이전트 메모리 온톨로지, OAuth 인증 서버, 그리고 향후 클러스터·분산 연산 에디션까지 포괄하는 제품 라인업으로 확장됐다.

| 계층 | 구성 요소 | 주요 역할 |
|---|---|---|
| 데이터베이스 코어 | `zeta4gd` (`redb` 기반) | 속성 그래프 + BM25 전문 색인 + HNSW 벡터 색인 + 온톨로지 단일 트랜잭션 커밋 |
| 질의 · 프로토콜 | openCypher, HTTP/HTTPS(`9044`), Bolt(`9045`), gRPC(`9046`) | Neo4j 호환 Bolt 드라이버, HTTP 트랜잭션·검색 API, gRPC 관리·적재 표면 제공 |
| 문서 인덱싱 | `zeta4g-index` | 파일·디렉터리·URL·Git·S3 수집, 청킹, 임베딩, GraphRAG 엔터티 추출 후 gRPC 적재 |
| 에이전트 연동 | `zeta4g-mcp` · `zeta4g-auth` | LLM 클라이언트용 MCP 도구 노출(stdio 및 원격 HTTPS `/oauth/mcp`), 선택형 OAuth 서버 |
| 통합 클라이언트 | `z4g` (`zeta4g-tools` Apache-2.0) | Base·HA·GX 공통 CLI, Cypher 셸, 서버 초기화·등록·백업·온톨로지 관리 |

## 서버·인덱서·MCP 경계: 데이터베이스가 외부 LLM을 호출하지 않는 이유

Zeta4G 아키텍처에서 눈에 띄는 설계 원칙은 **책임의 엄격한 분리**다. 데이터베이스 서버(`zeta4gd`)는 외부 LLM이나 임베딩 모델 API 키를 받지 않으며, 외부 프로바이더를 직접 호출하지도 않는다. 대신 데이터 수집·청킹·임베딩 생성·엔터티 추출처럼 외부 모델 호출이 필요한 작업은 독립 도구인 `zeta4g-index`가 맡아 처리한 뒤 gRPC 적재 API로 서버에 원자적으로 커밋한다.

```mermaid
flowchart TB
  subgraph Sources["외부 소스 · 클라이언트"]
    Docs["로컬 문서 · Git · URL · S3"]
    App["앱 · Bolt 드라이버 · z4g CLI"]
    Agent["Codex · Claude Code · Antigravity"]
  end

  subgraph Edge["독립 경계 도구 (Homebrew 기본 포함)"]
    Idx["zeta4g-index\n청킹 · 임베딩 · GraphRAG 추출"]
    Mcp["zeta4g-mcp\nMCP stdio / HTTPS 게이트웨이"]
    Auth["zeta4g-auth\n선택형 OAuth 2.0 서버"]
  end

  subgraph Core["zeta4gd 단일 트랜잭션 엔진 (redb)"]
    Proto["HTTP/HTTPS 9044 · Bolt 9045 · gRPC 9046"]
    Graph["속성 그래프 · 온톨로지"]
    FT["Tantivy BM25 전문 색인"]
    Vec["HNSW 벡터 색인 · 코퍼스 청크"]
  end

  Docs --> Idx
  Idx -->|"gRPC 원자 적재"| Proto
  App -->|"Bolt / HTTP / gRPC"| Proto
  Agent --> Mcp
  Auth -.->|"OAuth 토큰 검증"| Mcp
  Mcp -->|"HTTP 검색 · Cypher · 메모리 API"| Proto
  Proto --> Graph
  Proto --> FT
  Proto --> Vec
```

이 경계 분리 덕분에 세 가지 실무 이점이 생긴다. 첫째, 데이터베이스 서버 프로세스가 외부 네트워크 장애나 LLM API 속도 제한에 휘말리지 않고 안정적인 지연 시간을 유지할 수 있다. 둘째, 로컬 임베딩 모델이든 상용 API든 프로바이더를 교체할 때 데이터베이스 엔진을 건드릴 필요 없이 `zeta4g-index` 설정만 바꾸면 된다. 셋째, `zeta4g-mcp` 역시 서버의 표준 HTTP 검색·그래프·메모리 API만 권한 범위 안에서 MCP 도구로 노출하므로, AI 에이전트에 데이터베이스 관리자 권한을 넘기지 않고도 안전한 최소 권한 연동을 구성할 수 있다.

## 31~36 MiB 네이티브 패키지: 플랫폼별 바이너리 구성 데이터

Rust로 작성된 네이티브 실행 파일의 강점은 배포 패키지 크기에서도 그대로 드러난다. 공식 [`v1.3.0` 서명 매니페스트(`release-manifest.json`)](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.0)에 기록된 5개 구성 요소의 압축 아카이브(`.tar.gz`) 크기를 플랫폼별로 집계하면, 서버·CLI·인덱서·MCP 브리지·OAuth 서버를 모두 합쳐도 약 31~36 MiB 수준이다.

![Zeta4G Base v1.3.0 플랫폼별 5개 네이티브 Rust 바이너리 압축 아카이브 크기를 비교한 가로 누적 막대 차트](./2026-12-22-zeta4g-base-architecture-and-roadmap/v130-package-footprint-ko.webp)

*사진: Zeta4 Now 제작(GitHub release-manifest.json 기반 자체 차트) · 출처: https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.0 · 라이선스: Zeta4 Now 자체 제작*

| 구성 요소 | macOS ARM64 | Linux ARM64 | Linux x86_64 |
|---|---:|---:|---:|
| `zeta4gd` (Base 서버) | 12.85 MiB | 13.47 MiB | 14.61 MiB |
| `zeta4g-index` (RAG/GraphRAG 인덱서) | 6.15 MiB | 7.05 MiB | 7.49 MiB |
| `z4g` (통합 CLI) | 4.55 MiB | 4.70 MiB | 5.03 MiB |
| `zeta4g-mcp` (MCP 브리지) | 4.12 MiB | 4.28 MiB | 4.65 MiB |
| `zeta4g-auth` (선택형 OAuth 서버) | 3.36 MiB | 3.51 MiB | 3.75 MiB |
| 합계(5개 아카이브) | 31.03 MiB | 33.01 MiB | 35.53 MiB |

각 바이너리 외에 릴리스에는 SHA-256 체크섬 파일, 서명 매니페스트, CycloneDX SBOM(`zeta4g-1.3.0-sbom.cdx.json`), 라이선스 BOM이 동봉된다. 또한 클라이언트 CLI(`z4g`)와 Bolt·gRPC 프로토콜 계약은 [`zeta4lab/zeta4g-tools`](https://github.com/zeta4lab/zeta4g-tools)에, Rust용 Bolt 드라이버는 [`zeta4lab/zeta4g-driver`](https://github.com/zeta4lab/zeta4g-driver)에 각각 Apache-2.0 라이선스로 공개돼 있어 외부 애플리케이션 통합과 감사가 용이하다.

## Base 공개 완료, HA·GX는 현재 검증 중: 3개 에디션 로드맵

Zeta4G는 처음부터 단일 머신 개발 환경에서 시작해 고가용성 클러스터와 대규모 분산 그래프 분석까지 같은 질의 언어와 클라이언트로 확장할 수 있도록 3개 에디션 구조를 채택했다. 중요한 점은 속성 그래프, 전문 검색, 벡터 검색, 온톨로지 기능이 세 에디션 모두에 공통으로 내장되며, 에디션 간 차이는 **구동 토폴로지와 분산 연산 계층**에 있다는 것이다.

| 에디션 | 구동 토폴로지 | 추가되는 핵심 기능 | 2026년 12월 현재 상태 |
|---|---|---|---|
| `Base` | 단일 노드 | 속성 그래프, BM25 전문, HNSW 벡터, 온톨로지, RAG/GraphRAG 적재, MCP, 선택형 OAuth | **Homebrew Tap 공개 (`v1.3.0`)** |
| `HA` | 3노드 이상 Raft 클러스터 | Raft 로그 복제, 리더 선출·자동 장애 조치(failover), 스냅샷 설치·로그 압축, 동적 멤버십 | **현재 검증 중 (이번 Homebrew 배포 제외)** |
| `GX` | HA 클러스터 기반 | 클러스터 위 분산 그래프 컴퓨팅(Pregel/BSP 엔진) 및 `z4g compute` 그래프 알고리즘 표면 | **현재 검증 중 (이번 Homebrew 배포 제외)** |

```mermaid
flowchart LR
  Base["Base 에디션\n단일 노드 · 공개 완료\nHomebrew v1.3.0"] -->|"동일 코어 엔진 · openCypher · Bolt/HTTP/gRPC"| HA["HA 에디션 (검증 중)\n3+ 노드 Raft 복제 · 장애 복구\n스냅샷 · 동적 멤버십"]
  HA -->|"동일 클러스터 토폴로지 확장"| GX["GX 에디션 (검증 중)\nPregel/BSP 분산 그래프 연산\nz4g compute · MCP 연산 도구"]
```

현재 `HA`와 `GX` 에디션은 다중 노드 복제 정합성, 스냅샷 복구, 클러스터 장애 시나리오, 분산 그래프 연산 검증을 진행 중이다. `Base` 릴리스 노트에서도 `HA`, `GX`, Docker 이미지는 이번 Homebrew 배포에 포함되지 않는다고 명시하고 있다. 다만 개발자 입장에서는 단일 노드 `Base`에서 작성한 openCypher 질의, 온톨로지 모델, `zeta4g-index` 파이프라인, `z4g` CLI 명령 체계가 상위 에디션에서도 동일한 프로토콜과 엔진 계약을 공유하도록 설계돼 있으므로, 지금 `Base`로 스키마와 RAG 워크플로우를 구축해 두면 향후 확장 시 재학습 부담을 줄일 수 있다.

## 온톨로지와 에이전트 메모리: 그래프 DB를 AI 워크플로우로 넓히는 열쇠

단순 벡터 유사도 검색만으로는 "어떤 설계 결정이 어떤 버그 수정의 원인이 되었는가" 혹은 "특정 장애 조치에 회귀 테스트가 연결되어 있는가" 같은 구조적 질문에 답하기 어렵다. Zeta4G는 논리 데이터베이스별로 스키마·제약 조건·온톨로지 모델을 정의하고 검증·추론할 수 있는 기능을 기본 제공한다.

실제로 [`zeta4lab/zeta4g-plugins`](https://github.com/zeta4lab/zeta4g-plugins)의 문서에서도 운영 팀이 장애(incident), 근본 원인(root cause), 수정(fix), 회귀 테스트(regression test)를 별도 클래스와 관계로 모델링해 "테스트 커버리지가 빠진 수정"을 직접 질의하는 사용자 정의 온톨로지 활용 사례를 소개한다. 여기에 더해 AI 코딩 에이전트를 위한 내장 에이전트 메모리 온톨로지가 제공돼 `decision`, `discovery`, `bugfix`, `constraint`, `preference`, `procedure`, `task`, `episode` 8가지 유형의 기억을 프로젝트 단위로 구조화해 저장하고 회상할 수 있다. 이 구조가 4부에서 다룰 `Zeta4G Pantry` 플러그인의 토대가 된다.

## 자료 참고 및 한계

- 본문의 패키지 크기 수치와 바이너리 구성은 `zeta4lab/homebrew-tap` `v1.3.0`의 서명된 `release-manifest.json` 원문 바이트 값을 1,048,576으로 나누어 MiB(소수점 둘째 자리 반올림)로 계산했다.
- `HA`와 `GX` 에디션은 현재 검증 단계에 있으며, 공개 벤치마크 수치나 최종 상용 배포 일정·과금 정책은 아직 공식 발표되지 않았다.
- Zeta4G 서버 엔진 소스 코드는 비공개이며, 클라이언트 CLI·프로토콜 계약(`zeta4lab/zeta4g-tools`), Rust Bolt 드라이버(`zeta4lab/zeta4g-driver`), Homebrew Formula 정의(`zeta4lab/homebrew-tap`)가 Apache-2.0으로 공개돼 있다.

## 출처

- [Zeta4G Base v1.3.0 릴리스 및 `release-manifest.json`](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.0)
- [zeta4lab/homebrew-tap README 및 Formula](https://github.com/zeta4lab/homebrew-tap)
- [zeta4lab/zeta4g-tools — Apache-2.0 클라이언트 CLI 및 프로토콜 계약](https://github.com/zeta4lab/zeta4g-tools)
- [zeta4lab/zeta4g-driver — Rust Bolt 프로토콜 드라이버](https://github.com/zeta4lab/zeta4g-driver)
- [zeta4lab/zeta4g-plugins — 사용자 정의 온톨로지 및 에이전트 메모리 안내](https://github.com/zeta4lab/zeta4g-plugins)
- [Zeta4Lab 공식 홈페이지](https://zeta4.net)
- [제타포랩, Rust로 만든 그래프 데이터베이스 Zeta4j를 Apache 2.0으로 공개 — Zeta4 Now](https://now.zeta4.net/a/2026-11-01-zeta4j-open-source)

---

이 글은 공개 출처를 바탕으로 AI가 자동 생성한 초안을 검토해 발행했으며, 중요한 판단 전에는 연결된 원문을 확인해야 합니다.
