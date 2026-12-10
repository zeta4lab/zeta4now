---
slug: aks-migration
title: "AKS 실전 이전 가이드"
subtitle: "5회 연재 · 완결"
summary: "지원 종료를 앞둔 관리형 NGINX, kubenet, pod 관리 ID, 구버전 클러스터, 노드 OS를 무중단으로 전환하는 실전 절차를 Microsoft 공식 문서 기준으로 정리했습니다."
kind: serial
status: completed
topic: cloud
planned_parts: 5
started_at: 2026-10-30T01:00:00+09:00
---

AKS에서 은퇴가 확정된 다섯 가지 핵심 구성 요소를 기한 전에 안전하게 교체하기 위한 실전 이전 가이드입니다. Gateway API 전환, Azure CNI Overlay 이관, 워크로드 ID 전환, 강제 업그레이드 대비, 노드 OS 교체의 전제 조건과 절차를 담았습니다.
