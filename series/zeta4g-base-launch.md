---
slug: zeta4g-base-launch
title: "Zeta4G Base Homebrew 공개 특집: 내 기기에서 바로 여는 그래프·RAG·에이전트 메모리"
subtitle: "Zeta4Lab 제품 특집호 · 4부작 완결"
summary: "Rust 그래프 데이터베이스 Zeta4G의 단일 노드 Base 에디션(v1.3.0)이 Homebrew Tap으로 공개됐습니다. 패키지 구성과 단일 트랜잭션 엔진 구조, 현재 검증 중인 HA·GX 로드맵, 365일 카드 없는 무료 체험·실전 설치 가이드, 그리고 Codex용 Zeta4G Pantry 플러그인까지 4부작으로 정리했습니다."
kind: special
status: completed
topic: zeta4
planned_parts: 4
started_at: 2026-12-22T09:00:00+09:00
updated_at: 2026-12-22T11:30:00+09:00
cover: ./zeta4g-base-launch/cover.webp
cover_alt: "어두운 에메랄드빛 공간 위 노트북 상단으로 정교한 3차원 지식 그래프 노드와 연결선이 펼쳐진 Zeta4G Base Homebrew 공개 특집 표지"
cover_credit: "사진: Zeta4 Now 제작(AI 생성 이미지) · 출처: https://now.zeta4.net · 라이선스: Zeta4 Now 자체 제작"
---

제타포랩(Zeta4Lab)이 Rust로 작성한 그래프 데이터베이스 `Zeta4G`의 단일 노드 `Base` 에디션을 공식 Homebrew Tap(`zeta4lab/homebrew-tap`, 최신 `v1.3.0`)으로 공개했습니다. 이제 macOS Apple Silicon, Linux ARM64, Linux x86_64 환경에서 `brew install zeta4lab/tap/zeta4g` 명령 한 줄로 서버(`zeta4gd`), 통합 CLI(`z4g`), MCP 브리지(`zeta4g-mcp`), RAG/GraphRAG 인덱서(`zeta4g-index`), 선택형 OAuth 서버(`zeta4g-auth`)까지 5개 네이티브 바이너리를 한 번에 설치할 수 있습니다.

Zeta4G는 속성 그래프(property graph), Tantivy 기반 BM25 전문 색인, HNSW 벡터 색인, 온톨로지를 단일 `redb` 트랜잭션 안에서 함께 다루는 엔진입니다. 단일 노드 `Base`, 3노드 이상 Raft 클러스터 `HA`, 분산 그래프 연산(Pregel/BSP) `GX`가 같은 코어 엔진과 프로토콜을 공유하도록 설계됐으며, 현재 `Base` 에디션이 먼저 Homebrew로 공개됐고 `HA`와 `GX` 에디션은 클러스터 복제·장애 복구·분산 연산 검증을 진행 중입니다.

이 4부작 특집호는 Zeta4G Base Homebrew 공개의 핵심 내용과 검증 근거(1부), 단일 트랜잭션 엔진 아키텍처와 검증 중인 HA·GX 로드맵(2부), 5분 설치·365일 카드 없는 무료 체험·라이선스 구조와 GraphRAG 인덱싱 실전 안내(3부), 그리고 `zeta4lab/zeta4g-plugins`로 공개된 AI 코딩 에이전트 장기 기억·인수인계 플러그인 `Zeta4G Pantry`(`0.3.0-beta.2`) 해부(4부)로 구성했습니다. 1부와 4부에서는 제타포랩 공식 유튜브 채널([`@zeta4lab`](https://www.youtube.com/@zeta4lab))에 올라온 [한국어 소개 쇼츠](https://www.youtube.com/shorts/eHxZfTOZGOA)와 [영문 소개 쇼츠](https://www.youtube.com/shorts/DUCXGlKG7cA)도 함께 재생해 볼 수 있습니다.
