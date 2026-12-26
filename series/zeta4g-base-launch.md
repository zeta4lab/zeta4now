---
slug: zeta4g-base-launch
title: "Zeta4G Base Homebrew 공개 특집: 내 기기에서 바로 여는 그래프·RAG·에이전트 메모리"
subtitle: "Zeta4Lab 제품 특집호 · 4부작 완결"
summary: "Rust 그래프 데이터베이스 Zeta4G의 단일 노드 Base 에디션이 공식 Homebrew Tap으로 v1.3.0 초기 공개를 거쳐 2026년 12월 26일 기준 v1.6.0까지 업데이트됐습니다. 5개 네이티브 바이너리 구성과 아키텍처, 안전한 테스트 홈 빠른 시작·365일 카드 없는 무료 체험·라이선스, Codex와 Claude Code를 지원하는 Zeta4G Pantry 0.3.0-beta.12, 그리고 Base·Pantry 공식 위키 안내까지 4부작으로 정리했습니다."
kind: special
status: completed
topic: zeta4
planned_parts: 4
started_at: 2026-12-22T09:00:00+09:00
updated_at: 2026-12-26T13:30:00+09:00
cover: ./zeta4g-base-launch/cover.webp
cover_alt: "어두운 에메랄드빛 공간 위 노트북 상단으로 정교한 3차원 지식 그래프 노드와 연결선이 펼쳐진 Zeta4G Base Homebrew 공개 특집 표지"
cover_credit: "사진: Zeta4 Now 제작(AI 생성 이미지) · 출처: https://now.zeta4.net · 라이선스: Zeta4 Now 자체 제작"
---

제타포랩(Zeta4Lab)이 Rust로 개발한 단일 노드 그래프 데이터베이스 `Zeta4G Base` 에디션을 공식 Homebrew Tap(`zeta4lab/homebrew-tap`)으로 공개했습니다. 2026년 12월 21일 다중 플랫폼 초기 공개판 `v1.3.0`을 기준으로 출발한 이 특집호는 2026년 12월 26일 공개된 최신 `v1.6.0`과 에이전트 플러그인 `Zeta4G Pantry`(`0.3.0-beta.12`), 그리고 공식 위키 문서에 맞춰 전면 개정했습니다. 이제 Apple Silicon macOS, Linux ARM64, Linux x86_64 환경에서 `brew install zeta4lab/tap/zeta4g` 한 줄로 서버(`zeta4gd`), 통합 CLI(`z4g`), MCP 브리지(`zeta4g-mcp`), RAG/GraphRAG 인덱서(`zeta4g-index`), 선택형 원격 OAuth 인가 서버(`zeta4g-auth`)까지 5개 네이티브 바이너리를 함께 설치할 수 있습니다(Intel Mac 미지원).

Zeta4G Base는 속성 그래프(property graph), OpenCypher(HTTP·Bolt), gRPC 관리, DB별·공용 온톨로지, 단일 MVCC 스냅샷 기반 BM25 전문·HNSW 벡터 파생 색인을 단일 노드 서버에 통합합니다. 현재 공식 Homebrew Tap을 통해 공개 배포되는 에디션은 단일 노드 `Base` 전용이며, `HA`와 `GX` 클러스터 에디션은 공개 출시되지 않았습니다.

이 4부작 특집호는 Zeta4G Base의 `v1.3.0` 초기 공개부터 `v1.6.0`까지의 변화와 검증 근거(1부), 단일 스냅샷 통합 구조·패키지 크기·Rust Bolt 드라이버 `0.2.0` 호환성 및 공개 범위(2부), 기존 운영 Homebrew 홈을 건드리지 않는 안전한 테스트 홈 빠른 시작·365일 카드 없는 무료 체험·라이선스와 GraphRAG 인덱싱 안내(3부), 그리고 Codex CLI와 Claude Code를 지원하는 장기 기억·인수인계 플러그인 `Zeta4G Pantry`(`0.3.0-beta.12`) 해부(4부)로 구성했습니다. 세부 명령과 운영 절차는 [Zeta4G Homebrew Tap 공식 위키(한국어)](https://github.com/zeta4lab/homebrew-tap/wiki/Home-ko)와 [Zeta4G Pantry 공식 위키(한국어)](https://github.com/zeta4lab/zeta4g-plugins/wiki/Home-ko)에서 확인할 수 있으며, 1부와 4부에서는 제타포랩 공식 유튜브 채널([`@zeta4lab`](https://www.youtube.com/@zeta4lab))의 [한국어 소개 쇼츠](https://www.youtube.com/shorts/eHxZfTOZGOA)와 [영문 소개 쇼츠](https://www.youtube.com/shorts/DUCXGlKG7cA)도 함께 볼 수 있습니다.
