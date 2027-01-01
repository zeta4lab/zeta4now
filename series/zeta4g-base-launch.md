---
slug: zeta4g-base-launch
title: "Zeta4G Base Homebrew 공개 특집: 내 기기에서 바로 여는 그래프·RAG·에이전트 메모리"
subtitle: "Zeta4Lab 제품 특집호 · 4부작 완결"
summary: "Base v1.11.0의 반복 조회 개선부터 설치와 데이터 보존, Pantry 0.6.2의 개인 프로젝트 연결까지 네 편으로 안내합니다."
kind: special
status: completed
topic: zeta4
planned_parts: 4
started_at: 2026-12-22T09:00:00+09:00
updated_at: 2027-01-01T15:11:29+09:00
cover: ./zeta4g-base-launch/cover.webp
cover_alt: "어두운 에메랄드빛 공간 위 노트북 상단으로 정교한 3차원 지식 그래프 노드와 연결선이 펼쳐진 Zeta4G Base Homebrew 공개 특집 표지"
cover_credit: "사진: Zeta4 Now 제작(AI 생성 이미지) · 출처: https://now.zeta4.net · 라이선스: Zeta4 Now 자체 제작"
---

제타포랩의 단일 노드 그래프 데이터베이스 [Zeta4G Base v1.11.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.11.0)은 Homebrew로 설치합니다. 기존 데이터베이스를 올리는 분은 메모리 서비스를 운영하는지 먼저 확인하세요. Base의 저장 형식은 그대로이고 에이전트 메모리의 온톨로지는 2.2.0으로 바뀝니다.

1부에서는 같은 요청을 반복할 때 메모리 사용과 준비 상태 검사가 어떻게 달라지는지 살펴봅니다. 2부는 검색 결과가 보이는 시점과 세 플랫폼의 다운로드 크기를, 3부는 별도 테스트 홈에서의 첫 질의와 운영 데이터 보호 절차를 다룹니다.

4부는 [Pantry 0.6.2](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/v0.6.2)로 기기를 옮겨 작업을 이어 갈 때 어떤 정보가 남는지 설명합니다. 저장소 연결, 검토한 요약의 저장, 원문이 포함될 수 있는 작업 기록 전송에는 각각 다른 조건이 있습니다.
