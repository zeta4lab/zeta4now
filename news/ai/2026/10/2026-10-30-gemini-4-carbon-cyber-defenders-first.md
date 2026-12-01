---
title: 구글 Gemini 4 Carbon 공개…독립 지수 1위는 확인됐지만 나머지는 구글 발표뿐
slug: 2026-10-30-gemini-4-carbon-cyber-defenders-first
topic: ai
published_at: 2026-10-30T00:05:00+09:00
tags:
  - Google
  - Gemini
  - Gemini 4 Carbon
  - 프런티어 모델
  - 사이버보안
  - AI 안전
summary: 구글이 Argon 전면 공개 2주 만에 후속 플래그십 Gemini 4 Carbon을 발표했다. Artificial Analysis 지수 v5.0의 59점 1위는 독립 평가로 확인되지만, 보안·안전성 수치는 구글 자체 발표다. 당분간은 Fairwind 보안 방어자만 쓸 수 있다.
generated_by: claude
model: claude-opus-5-5
updated_at: 2026-12-01T09:10:00+09:00
tracking:
  status: closed
  last_update:
    at: 2026-12-01T09:10:00+09:00
    note: 12월 1일 도입 가격 종료 뒤 입력 4달러·출력 20달러 인상 적용, Vertex AI 제공 확인 및 무료 등급 미제공 반영
---

# 구글 Gemini 4 Carbon 공개…독립 지수 1위는 확인됐지만 나머지는 구글 발표뿐

## 갱신: 1위는 2주를 못 버텼다

구글은 11월 10일 Carbon을 유료 사용자에게 일반 공개했다. 발표 당시 유일한 독립 검증 수치였던 '종합 지수 1위'는 그사이 사라졌다. Artificial Analysis가 지수를 v5.0.1로 돌리며 다른 모델을 다시 매긴 결과 Carbon(High)은 60점으로 4위이고, 1위는 11월 9일 공개된 Claude Fable 5.2(max) 65점이다. Argon은 새 지수에서 50점으로, 발표 시점에 비교 기준으로 쓰였던 v4.3.2의 53점보다 낮게 나왔다(지수 세부 항목이 바뀌었으므로 버전이 다른 점수를 직접 비교할 수는 없다). 이 기사가 발행 당시 "다른 모델들이 새 지수로 다시 평가된 뒤에야 판단할 수 있다"고 유보한 지점이 그대로 확인됐다. 프런티어 모델의 '1위'는 길어도 2주짜리 표시라는 뜻이고, 그 2주 동안 외부에서 검증할 수 없었던 보안·안전성 수치는 이번에도 구글 자체 발표로만 늘었다.

공개 일정만은 예측 가능했다. Argon은 Fairwind 선공개(9월 30일)에서 전면 공개(10월 13일)까지 13일이 걸렸고, Carbon도 10월 28일에서 11월 10일까지 똑같이 13일이 걸렸다. "가능한 한 빨리"라는 모호한 표현 뒤에는 사실상 고정된 2주짜리 내부 절차가 있었다고 보는 것이 타당하다.

## 한눈에 보기

구글은 10월 28일(미국 시간) 새 플래그십 모델 Gemini 4 Carbon을 발표했다. 10월 13일 [Gemini 4 Argon](https://now.zeta4.net/a/2026-10-15-gemini-4-argon-general-availability)을 전면 공개한 지 2주 만이다. 구글은 Carbon을 지금까지 만든 모델 가운데 가장 강하다고 소개하며 사이버보안과 장시간 작업을 강점으로 내세웠다. 이 가운데 외부에서 독립적으로 확인되는 것은 Artificial Analysis 종합 지수 점수 하나뿐이다. 이번 주부터는 일부 사이버 방어자만 쓸 수 있고, 일반 공개 날짜는 정해지지 않았다.

## 무엇이 검증됐고 무엇이 구글의 주장인가

독립적으로 확인되는 것은 종합 지수 점수다. 외부 평가 기관 Artificial Analysis는 자체 Intelligence Index v5.0에서 Carbon(High)에 59점을 매겼고, 자신들이 독립적으로 측정한 결과라고 밝힌다. 다만 v5.0은 최근 개편된 지수다. 발표 시점에 Artificial Analysis의 다른 모델 페이지에는 아직 이전 버전인 v4.3.2 점수가 많이 남아 있다. Argon은 v4.3.2에서 53점이고, 같은 v5.0 기준 점수는 확인되지 않는다. 그래서 "1위"가 얼마나 앞선 것인지는 다른 모델들이 새 지수로 다시 평가된 뒤에야 판단할 수 있다.

2026년 11월 14일 확인한 결과는 이렇다. 지수는 v5.0.1로 올랐고 80개 모델이 같은 기준으로 매겨졌다. Carbon(High)은 60점 4위, Argon(High)은 50점 22위이며, 상위는 Claude Fable 5.2(max 65점, xhigh·high 각 62점)가 가져갔다. Carbon(Medium)은 58점, Claude Opus 5.5(max)는 59점이다. 발표 시점의 '1위'는 비교 대상이 아직 새 지수로 매겨지지 않은 상태에서 나온 표시였다.

나머지 수치는 모두 구글의 자체 발표다. 보안 벤치마크, 안전성 수치, Chrome 팀의 비교, 보안 기업 Wiz의 평가는 구글 블로그에만 실렸고, 독립 재현 결과는 아직 없다. 구글은 외부 벤치마크를 안전장치(guardrail)를 끈 상태에서 쟀다고 밝혔다. 일반 사용자가 받게 될 모델과는 조건이 다를 수 있다는 뜻이다. Argon 때도 구글은 1위를 내세웠지만, 독립 평가는 '1위'와 '동률'로 갈렸다.

## 성능 수치

| 항목 | 결과 | 출처 |
|---|---|---|
| Artificial Analysis Intelligence Index v5.0 | 59점, 1위(발표 시점) | Artificial Analysis(독립 측정) |
| Artificial Analysis Intelligence Index v5.0.1 | 60점, 80개 모델 중 4위(2026-11-14 확인) | Artificial Analysis(독립 측정) |
| SEC-bench Pro(취약점 찾기) | 88.2% | 구글 발표 |
| ExploitGym(취약점 악용) | 54.8% | 구글 발표 |
| CWE-bench(패치) | 71.0% | 구글 발표 |
| WebDev Arena | 1768점, 4위(+89 Elo) | 구글 발표 |

구글은 내부 평가에서 안전한 코드를 만드는 성공률이 Argon보다 2배 넘게 높아졌다고 했다. Chrome 팀은 품질 좋은 패치를 만드는 능력에서 Carbon이 "다른 연구소의 대형 프런티어 모델"보다 10배 넘게 앞섰다고 밝혔지만, 비교한 모델의 이름은 공개하지 않았다.

## 안전성: 구글이 제시한 내부 수치

구글은 다음 수치를 제시했다. 모두 자체 평가다.

- Terminal-Bench 4.0 부정행위율: 0.0%
- 내부 코딩 환경의 심각한 정렬 이탈 경보: 80% 가까이 감소
- Gray Swan 간접 프롬프트 주입 공격 성공률: Argon의 0.7%에서 0%로
- 근거 없는 주장: Argon의 절반 수준

11월 10일 일반 공개 글에서 구글은 수치를 더 붙였다. 적응형 레드팀 에이전트의 공격 경로 99%를 막았고, 시도당 돌파율은 Argon 3.1%에서 0.8%로 낮아졌으며, Gray Swan 시험에서 자동화 사이버공격 질의 성공률은 Argon 9.86%에서 2.17%로 줄었다고 했다. 375개 과제로 구성한 에이전트 정직성 벤치마크는 Argon 70%에 Carbon 92%였고, Trajectory Labs가 132시간·1만 3,000여 건 요청으로 시험해 새로운 범용 탈옥을 찾지 못했다고 덧붙였다. 성능 쪽으로는 CursorBench 4.0, Perplexity WANDR, Zapier AutomationBench에서 1위, Multimodal Knowledge Agent에서 2위라고 밝혔다. 이 수치는 모두 구글이 고른 벤치마크와 구글이 인용한 외부 평가이고, 독립 재현 결과는 여전히 없다. 2주 전 발표와 달라진 것은 숫자의 양이지 검증 구조가 아니다.

## 누가 언제 쓸 수 있나

Carbon도 Argon과 같은 순서로 공개된다. 먼저 Fairwind 프로그램으로 보안 방어자에게 열고, 신뢰할 수 있는 파트너로 범위를 차츰 넓힌다. Fairwind는 정부, 국가 사이버 당국, 핵심 기반시설 운영자, 주요 기술 플랫폼을 우선하는 조기 접근 프로그램이다. 구글은 신청 기관을 모두 심사하며, 현재 전 세계 650곳이 넘는 파트너와 일한다고 밝혔다. 미국 정부의 자발적 출시 전 모델 시험 절차에도 참여하고 있다고 했다. 일반 공개는 안전장치에 대한 피드백을 더 모은 뒤 "가능한 한 빨리" 하겠다고만 했다.

Argon은 9월 30일 Fairwind로 먼저 열렸고, 13일 뒤인 10월 13일 전면 공개됐다. Carbon이 같은 간격을 따를지는 정해지지 않았다. 일반 사용자가 직접 써 볼 수 없는 동안에는 구글의 성능 주장을 외부에서 검증할 길도 좁다.

11월 10일 구글은 Carbon을 일반 공개했다. Argon과 똑같이 13일 만이다. 유료 개발자와 기업은 Google AI Studio와 Gemini for business의 API로 쓰고, Google AI Ultra 가입자는 Gemini 앱, 검색의 AI 모드, Antigravity에서 쓴다. Android Studio 유료 등급과 기업용 CodeMender에도 들어갔다. AI Pro 등급에는 Carbon이 아니라 Argon이 그대로 남는다. 무료 API 등급은 없고, 과학자에게는 Antigravity 최상위 등급을 6개월 무료로 주는 지원 프로그램(심사·정원 제한)이 따로 있다. 사이버 방어자용 Fairwind 신청도 계속 받는다. 구글은 Argon을 여전히 대부분의 코딩·사무 작업의 기본 선택으로 권하고, Carbon은 복잡한 디버깅이나 열린 과학 연구처럼 한계를 밀어붙이는 일에 쓰라고 안내한다([구글 블로그](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/), [9to5Google](https://9to5google.com/2026/11/10/gemini-app-4-carbon/)).

## 가격

API 도입 가격은 Argon과 같다. 100만 토큰당 입력 2달러, 출력 10달러이고, 캐시된 입력은 95% 할인된다. 도입 기간이 끝나면 입력 4달러, 출력 20달러로 오른다. 구글은 Carbon의 도입 가격이 언제 끝나는지 밝히지 않았다(Argon은 11월 30일까지다).

11월 10일 글의 각주에서 구글은 Carbon의 도입 가격도 2026년 11월 30일에 끝나고 그 뒤 입력 4달러, 출력 20달러가 적용된다고 밝혔다. 일반 공개 20일 뒤에 값이 두 배가 된다는 뜻이고, 결국 Argon과 Carbon의 가격표는 상위 모델이 바뀌어도 같은 날 같은 폭으로 움직인다. 모델 등급 사이의 가격 차이가 아니라 출시 시기에 따른 할인이 가격을 정하고 있는 셈이다.

2026년 12월 1일 Google AI Studio와 Google Cloud Model Garden(Vertex AI) 공식 가격표를 확인한 결과, 도입 가격 종료와 함께 예정대로 전 구간 요금이 두 배로 인상됐다. Gemini API(Google AI Studio) Standard 유료 등급은 12월 1일부터 100만 토큰당 입력 4.00달러, 출력(사고 토큰 포함) 20.00달러, 암묵적 컨텍스트 캐싱 0.20달러(명시적 캐싱 미지원)가 적용되며, Batch 유료 등급도 입력 2.00달러·출력 10.00달러·캐싱 0.10달러로 각각 두 배 올랐다([Google AI Studio 가격표](https://aistudio.google.com/docs/pricing)). 무료 등급(Free Tier)은 여전히 제공되지 않으며, 사고 토큰과 그라운딩 시스템 지시·함수 선언까지 모든 토큰이 과금 대상이다. Google Cloud Vertex AI(Model Garden)에서도 `Gemini 4 Carbon` 제공이 확인됐으며, 12월 1일부터 Standard Global 기준 입력 4.00달러·캐시 읽기 0.20달러·출력 20.00달러(Non-global 리전은 입력 4.40달러·캐시 0.22달러·출력 22.00달러)가 적용된다. 도입 할인에서 원래 제외됐던 `Gemini 4 Carbon Cyber Permissive` 변형 역시 동일한 4.00달러·20.00달러(Global) 기준을 따른다([Google Cloud Model Garden 가격표](https://cloud.google.com/model-garden/pricing), [Vertex AI 모델 문서](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon)).

## 갱신 기록

- 2026-11-14: 11월 10일 Gemini 4 Carbon 일반 공개, Artificial Analysis v5.0.1 재평가 결과(Carbon 60점 4위, Claude Fable 5.2 65점 1위, Argon 50점), 구글이 추가 공개한 안전성·성능 수치, 도입 가격 종료일(11월 30일) 반영
- 2026-12-01: 12월 1일 도입 가격 종료 뒤 공식 가격표 인상 적용(Standard 입력 4달러·출력 20달러·캐싱 0.20달러, Batch 입력 2달러·출력 10달러), Vertex AI 제공 확인 및 무료 등급 미제공 유지 반영. 추적 종료

## 출처

- [Gemini API Pricing — Google AI Studio (2026-12-01 확인)](https://aistudio.google.com/docs/pricing)
- [Model Garden / Vertex AI Pricing — Google Cloud (2026-12-01 확인)](https://cloud.google.com/model-garden/pricing)
- [Gemini 4 Carbon — Google Cloud Vertex AI 문서 (2026-12-01 확인)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon)
- [Gemini 4 Carbon: our next frontier model — Google 공식 블로그(2026-10-28)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/)
- [Gemini 4 Carbon — Artificial Analysis](https://artificialanalysis.ai/models/gemini-4-carbon)
- [Gemini 4 Argon — Artificial Analysis](https://artificialanalysis.ai/ko/models/gemini-4-argon)
- [Fairwind Program — Google DeepMind](https://deepmind.google/fairwind-program)
- [Gemini 4 Carbon is now available — Google 공식 블로그(2026-11-10)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/)
- [Gemini 4 Carbon rolling out to Gemini app for AI Ultra, Argon remains — 9to5Google(2026-11-10)](https://9to5google.com/2026/11/10/gemini-app-4-carbon/)
- [Claude Fable 5.2 — Artificial Analysis](https://artificialanalysis.ai/models/claude-fable-5-2)
- [Artificial Analysis 모델 리더보드](https://artificialanalysis.ai/leaderboards/models)

---

이 글은 공개 출처를 바탕으로 AI가 자동 생성한 초안을 검토해 발행했으며, 중요한 판단 전에는 연결된 원문을 확인해야 합니다.
