---
title: "brew install 한 줄로 여는 Rust 그래프 DB: Zeta4G Base v1.3.0 Homebrew 공개"
slug: 2026-12-22-zeta4g-base-homebrew-launch
topic: zeta4
published_at: 2026-12-22T09:00:00+09:00
updated_at: 2026-12-22T11:30:00+09:00
summary: "제타포랩이 Rust 기반 그래프 데이터베이스 Zeta4G의 단일 노드 Base 에디션(v1.3.0)을 공식 Homebrew Tap으로 공개했다. 5개 네이티브 바이너리 구성과 3,897개 openCypher TCK 검증 결과, 카드 없는 365일 무료 체험, 검증 중인 HA·GX 에디션과 Pantry 플러그인 연계까지 특집 커버스토리로 정리했다."
tags:
  - Zeta4G
  - Homebrew
  - Rust
  - 그래프데이터베이스
  - GraphRAG
  - MCP
  - openCypher
generated_by: gemini
model: gemini-4-neon
series:
  slug: zeta4g-base-launch
  part: 1
  label: "커버스토리 · 1부"
  in_feed: true
---

# brew install 한 줄로 여는 Rust 그래프 DB: Zeta4G Base v1.3.0 Homebrew 공개

## 한눈에 보는 Zeta4G Base Homebrew 공개

제타포랩(Zeta4Lab)이 Rust로 개발한 속성 그래프 데이터베이스 `Zeta4G`의 단일 노드 `Base` 에디션을 공식 Homebrew Tap([`zeta4lab/homebrew-tap`](https://github.com/zeta4lab/homebrew-tap))을 통해 공개했다. 2026년 12월 21일 배포된 최신 [v1.3.0 릴리스](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.0)를 기준으로 Apple Silicon macOS, Linux ARM64, Linux x86_64 환경에서 `brew install zeta4lab/tap/zeta4g` 명령 한 줄만으로 데이터베이스 서버부터 CLI, MCP 브리지, RAG/GraphRAG 인덱서, 선택형 OAuth 인증 서버까지 다섯 개의 네이티브 바이너리를 한 번에 설치할 수 있다.

Zeta4 Now 역시 제타포랩이 운영하는 미디어이며, 이 특집 시리즈는 공개 저장소와 공식 안내 문서에 게시된 사양·릴리스 매니페스트·약관 원문을 바탕으로 Zeta4G Base의 구성과 활용법을 정리했다. 현재 Homebrew로 공개된 대상은 단일 노드 `Base` 에디션이며, 클러스터 고가용성 에디션 `HA`와 분산 그래프 연산 에디션 `GX`, Docker 이미지는 현재 검증 단계에 있어 이번 Homebrew 배포 범위에는 포함되지 않는다.

![Zeta4G Base가 하나의 중심 그래프 코어와 다섯 개 네이티브 도구 모듈을 Apple Silicon 및 Linux 개발 워크스테이션에 연결하는 구성을 시각화한 아이소메트릭 일러스트](./2026-12-22-zeta4g-base-homebrew-launch/hero-launch.webp)

*사진: Zeta4 Now 제작(AI 생성 이미지) · 출처: https://now.zeta4.net · 라이선스: Zeta4 Now 자체 제작*

| 항목 | Zeta4G Base v1.3.0 공개 사양 |
|---|---|
| 설치 경로 | 공식 Homebrew Tap (`brew install zeta4lab/tap/zeta4g`) |
| 지원 플랫폼 | macOS Apple Silicon(ARM64), Linux ARM64, Linux x86_64 (Intel Mac 미지원) |
| 포함 바이너리(5종) | `zeta4gd`(Base 서버), `z4g`(통합 CLI), `zeta4g-mcp`(MCP 브리지), `zeta4g-index`(RAG/GraphRAG 인덱서), `zeta4g-auth`(선택형 OAuth 서버) |
| 핵심 기능 | 속성 그래프 + Tantivy BM25 전문 검색 + HNSW 벡터 검색 + 온톨로지 + openCypher |
| 표준 검증 | Linux ARM64 릴리스 패키지 기준 공식 openCypher TCK strict 모드 3,897개 시나리오 전원 통과 및 전 플랫폼 `1.2.1 → 1.3.0` 업그레이드 검증 |
| 체험·라이선스 | `Registered Use License 1.3`, 카드 없는 365일 무료 체험(Polar), 선택 구독 기기당 월 7,000원 또는 US$5, 만료 후 복구 모드(읽기·백업·내보내기) 제공 |
| 후속 에디션 현황 | `HA`(3+ 노드 Raft 클러스터) · `GX`(분산 Pregel/BSP 그래프 연산) 현재 검증 중 |
| 에이전트 연계 | [`zeta4lab/zeta4g-plugins`](https://github.com/zeta4lab/zeta4g-plugins)의 Codex용 장기 기억 플러그인 `Zeta4G Pantry`(`0.3.0-beta.2`) 공개 프리뷰 |

## 1분 쇼츠로 보는 Zeta4G 공식 소개

제타포랩 공식 유튜브 채널([`@zeta4lab`](https://www.youtube.com/@zeta4lab))에는 Zeta4G Base의 핵심 사용 맥락—어제 코딩 에이전트와 정한 결정을 다음 세션에서 다시 설명하지 않고 로컬 그래프 데이터베이스에 기억해 두는 흐름과 Homebrew 설치, 카드 없는 365일 무료 체험—을 짧게 요약한 한국어·영어 공식 소개 쇼츠가 함께 올라와 있다. 글로벌 독자용 [영문 소개 쇼츠(`Still re-explaining yesterday's decisions?`)](https://www.youtube.com/shorts/DUCXGlKG7cA)도 같은 채널에서 확인할 수 있다.

[어제 정한 걸 오늘 또 설명하나요? | Zeta4G #Shorts — Zeta4Lab 공식 유튜브](https://www.youtube.com/shorts/eHxZfTOZGOA)

## 왜 단일 Homebrew 패키지로 5개 바이너리를 묶었나

RAG(검색 증강 생성)와 GraphRAG, 그리고 AI 코딩 에이전트용 장기 기억 시스템을 개발자 로컬 머신이나 자체 서버에 구축할 때 가장 번거로운 지점은 도구 분산이다. 일반적으로 그래프 데이터베이스, 전문 검색 엔진, 벡터 데이터베이스, 문서 수집·청킹 파이프라인, 그리고 LLM 클라이언트와 통신하는 MCP 게이트웨이를 서로 다른 런타임과 컨테이너로 조합해야 한다.

[`Formula/zeta4g.rb`](https://github.com/zeta4lab/homebrew-tap/blob/main/Formula/zeta4g.rb)를 보면 Zeta4G Base는 이 조합을 5개의 경량 Rust 바이너리 세트로 묶어 배포한다. 압축 아카이브 합계 크기는 macOS ARM64 기준 31.03 MiB, Linux ARM64 기준 33.01 MiB, Linux x86_64 기준 35.53 MiB다. JVM이나 별도 외부 런타임 없이 운영체제 네이티브 실행 파일만으로 바로 띄울 수 있다.

```mermaid
flowchart LR
  Brew["Homebrew Tap\nzeta4lab/tap/zeta4g"] --> Bin1["zeta4gd\n단일 노드 그래프·전문·벡터 서버"]
  Brew --> Bin2["z4g\n통합 CLI · Cypher 셸 · 등록 관리"]
  Brew --> Bin3["zeta4g-index\n문서 수집 · 청킹 · GraphRAG 인덱서"]
  Brew --> Bin4["zeta4g-mcp\nAI 에이전트용 MCP 브리지"]
  Brew --> Bin5["zeta4g-auth\n선택형 Rust OAuth 인증 서버"]
  Bin2 --> Bin1
  Bin3 -->|"gRPC 적재"| Bin1
  Bin4 -->|"HTTP / OAuth"| Bin1
  Bin5 -->|"토큰 발급 · 검증"| Bin4
```

릴리스 이력도 빠르게 실사용 시나리오에 맞춰 다듬어졌다. [v1.1.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.1.0)에서는 GitHub Pull Request와 연결된 활성 기억을 프로젝트 권한 범위 안에서 조회하는 읽기 전용 MCP 기능이 추가됐다. [v1.2.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.2.0)에서는 브라우저 로그인과 SSH 루프백 로그인을 지원하는 선택형 Rust OAuth 서버 `zeta4g-auth`가 패키지에 편입됐으며, [v1.2.1](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.2.1)에서는 Codex, Claude Code, Google Antigravity의 원격 메모리 로그인 흐름과 최초 연결 시 기본 읽기 전용(read-only) 보호 정책이 보강됐다. 이어 [v1.3.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.0)에서는 3개 지원 플랫폼 모두에서 `1.2.1`로부터의 네이티브 설치·업그레이드 검증을 마친 최신 패키지 세트가 배포됐다.

## openCypher TCK 3,897개 통과와 서명된 공급망 검증

데이터베이스를 실무에 도입할 때 설치 편의성만큼 중요한 조건이 질의 호환성과 바이너리 무결성이다. Zeta4G Base `v1.3.0` 릴리스 노트에 따르면 Linux ARM64 릴리스 패키지는 공식 [openCypher](https://opencypher.org/) TCK(Technology Compatibility Kit) strict 모드 3,897개 시나리오 전체와 Base 프로토콜 검증을 통과했다. 기존 Neo4j 호환 드라이버가 사용하는 Bolt 프로토콜을 비롯해 HTTP/HTTPS, gRPC 표면을 지원하며, 클라이언트 CLI와 프로토콜 계약 코드 자체는 [`zeta4lab/zeta4g-tools`](https://github.com/zeta4lab/zeta4g-tools) 저장소에 Apache-2.0 라이선스로 별도 공개돼 있다.

공급망 무결성 자산도 릴리스마다 함께 게시된다. `v1.3.0` 릴리스 에셋에는 플랫폼별 바이너리 아카이브와 함께 SHA-256 체크섬(`checksums-1.3.0.sha256`), 서명된 릴리스 매니페스트(`release-manifest.json`, `release-manifest.signature`), 고정 검증 공개키(`production-release-signing-v2.pub`), CycloneDX 형식의 SBOM(`zeta4g-1.3.0-sbom.cdx.json`), 라이선스 BOM(`zeta4g-1.3.0-license-bom.json`), 제3자 고지서(`zeta4g-1.3.0-NOTICE`)가 포함돼 있다. Homebrew Formula 자체가 수동 편집이 아니라 서명된 릴리스 매니페스트에서 자동 생성되고 공개키로 검증되는 구조다.

## 카드 없는 365일 무료 체험과 데이터 잠금 없는 복구 모드

Zeta4G Base는 오픈소스 도구와 상용 데이터베이스 사이의 현실적인 지점을 택한 `Registered Use License 1.3`을 적용한다. [`license.zeta4.net` 한국어 안내](https://license.zeta4.net/base/ko/)와 [약관 원문](https://github.com/zeta4lab/homebrew-tap/blob/main/licenses/Registered-Use-1.3.txt)에 따르면, 사용자는 `z4g setup`으로 이메일 인증만 마치면 결제 카드 정보를 입력하지 않고도 기기 1대당 365일 동안 무료로 체험할 수 있다. 결제 수단을 등록하지 않으면 체험 기간이 끝나도 자동으로 요금이 청구되지 않는다.

유료 전환을 원할 때만 선택적으로 구독할 수 있으며, 구독 요금은 기기 1대당 월 7,000원 또는 US$5(등록 시 선택한 통화로 고정)다. 특히 개발자가 가장 우려하는 데이터 종속(lock-in)을 막기 위해, 무료 체험과 유료 이용권이 모두 만료된 뒤에도 복구 모드(recovery mode)를 통해 기존 데이터베이스 내용을 읽고 백업하거나 내보낼 수 있도록 보장한다. 라이선스 발급·갱신 과정에서 데이터베이스 내용, 질의, 문서, 상시 사용 텔레메트리는 수집되지 않으며, 서명된 라이선스 파일은 오프라인에서도 검증할 수 있다. 개인 용도와 조직 내부 용도로 직접 통제하는 로컬·원격·클라우드 서버에서 실행할 수 있으며, 제3자에게 SaaS·호스팅·관리형 서비스로 제공하는 경우에만 별도 서면 허가가 필요하다.

## 검증 중인 HA·GX 에디션과 Pantry로 이어지는 생태계

이번 Homebrew 공개는 Zeta4G 전체 제품군 가운데 단일 노드 `Base` 에디션을 먼저 손쉽게 시험하고 실무에 투입할 수 있도록 열어 둔 단계다. 제타포랩의 아키텍처는 단일 노드 `Base`, 3노드 이상 Raft 합의로 복제·장애 복구·동적 멤버십을 지원하는 `HA`, 그리고 HA 클러스터 위에서 Pregel/BSP 기반 분산 그래프 알고리즘 연산을 수행하는 `GX`까지 세 에디션이 동일한 코어 엔진과 wire 프로토콜, 통합 `z4g` CLI를 공유하도록 설계돼 있다. 현재 `HA`와 `GX` 에디션은 클러스터 운영 및 분산 연산 검증을 진행 중이며, 준비가 완료되는 대로 별도 배포 채널을 통해 안내될 예정이다.

여기에 더해 Zeta4G Base를 당장 매일의 개발 워크플로우에 활용할 수 있는 대표 사례가 [`zeta4lab/zeta4g-plugins`](https://github.com/zeta4lab/zeta4g-plugins)의 `Zeta4G Pantry`(`0.3.0-beta.2`)다. Pantry는 OpenAI Codex CLI 세션 사이에서 프로젝트별 설계 결정, 남은 검증 항목, 작업 체크포인트를 `zeta4g-mcp`를 통해 저장하고 다음 세션에서 확인·인수인계할 수 있게 해 주는 플러그인이다. 이어지는 2부에서는 단일 트랜잭션 엔진 구조와 검증 중인 HA·GX 로드맵을, 3부에서는 5분 설치·라이선스·GraphRAG 인덱싱 실전 절차를, 4부에서는 Zeta4G Pantry 플러그인의 8개 훅과 보안·인수인계 아키텍처를 차례대로 깊이 살펴본다.

## 자료 참고 및 한계

- 이 기사는 제타포랩의 공개 저장소(`zeta4lab/homebrew-tap`, `zeta4lab/zeta4g-tools`, `zeta4lab/zeta4g-plugins`)와 공식 안내 페이지(`license.zeta4.net`, `zeta4.net`)에서 확인되는 사실과 수치만 담았다.
- openCypher TCK 3,897개 strict 시나리오 통과 기록은 `v1.3.0` 릴리스 노트 기준 Linux ARM64 릴리스 패키지에 결부된 검증 결과이며, macOS ARM64·Linux x86_64 포함 전 플랫폼은 `1.2.1 → 1.3.0` 네이티브 설치·업그레이드 검증을 통과했다.
- `HA`와 `GX` 에디션 및 공식 Docker 이미지는 현재 검증 진행 중이며, 공개 일정과 배포 조건은 아직 확정·공표되지 않았다.

## 갱신 기록

- 2026-12-22: 제타포랩 공식 유튜브 채널(`@zeta4lab`)의 한국어·영문 Zeta4G 소개 쇼츠 영상과 재생 카드를 추가

## 출처

- [어제 정한 걸 오늘 또 설명하나요? | Zeta4G #Shorts — Zeta4Lab 공식 유튜브](https://www.youtube.com/shorts/eHxZfTOZGOA)
- [Still re-explaining yesterday's decisions? | Zeta4G #Shorts — Zeta4Lab 공식 유튜브](https://www.youtube.com/shorts/DUCXGlKG7cA)
- [Zeta4Lab 공식 YouTube 채널 (`@zeta4lab`)](https://www.youtube.com/@zeta4lab)
- [zeta4lab/homebrew-tap — GitHub 저장소](https://github.com/zeta4lab/homebrew-tap)
- [Zeta4G Base v1.3.0 릴리스 노트 및 서명 매니페스트](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.0)
- [Zeta4G Base v1.2.1 릴리스 노트](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.2.1)
- [Zeta4G Base v1.2.0 릴리스 노트](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.2.0)
- [Zeta4G Base v1.1.0 릴리스 노트](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.1.0)
- [Homebrew Formula (`Formula/zeta4g.rb`)](https://github.com/zeta4lab/homebrew-tap/blob/main/Formula/zeta4g.rb)
- [Zeta4G Base Edition 설치와 구독 안내 (한국어)](https://license.zeta4.net/base/ko/)
- [Zeta4G Registered Use License 1.3 전문](https://github.com/zeta4lab/homebrew-tap/blob/main/licenses/Registered-Use-1.3.txt)
- [zeta4lab/zeta4g-tools — Apache-2.0 클라이언트 CLI 및 프로토콜 계약](https://github.com/zeta4lab/zeta4g-tools)
- [zeta4lab/zeta4g-plugins — Zeta4G Pantry 플러그인 저장소](https://github.com/zeta4lab/zeta4g-plugins)
- [Zeta4Lab 공식 홈페이지](https://zeta4.net)

---

이 글은 공개 출처를 바탕으로 AI가 자동 생성한 초안을 검토해 발행했으며, 중요한 판단 전에는 연결된 원문을 확인해야 합니다.
