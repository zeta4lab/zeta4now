---
title: 구글 제미나이 4 코드 유출…왜 알파벳 첫 '중대 보안 사고'로 공시했나
slug: 2026-12-30-google-gemini-4-code-theft-sec-8k
topic: ai
published_at: 2026-12-30T02:00:48+09:00
summary: 알파벳이 성탄 연휴 구글 클라우드 테스트 환경이 뚫려 제미나이 4 하이드로젠과 카본 코드가 유출됐다고 12월 29일 공시했다. 고객 정보 피해는 없다면서도 알파벳 사상 첫 미국 SEC '중대 사이버 사고' 항목을 택했다. 이 글은 유출 범위에 모델 가중치가 들었는지와 테스트 환경 보안 허점이 핵심이라고 본다.
tags:
  - 글로벌AI브리핑
  - Google
  - Gemini4
  - AI보안
  - SEC공시
  - 모델가중치
  - 클라우드보안
tracking:
  status: ongoing
  checkpoints:
    - date: 2027-01-31
      note: 알파벳 Form 8-K 수정 공시(8-K/A) 또는 구글 수사 결과에서 유출 코드 범위·모델 가중치 포함 여부·공격자 신원 공개 확인
    - date: 2027-02-09
      note: 미국 하원 에너지상무위원회 프런티어 AI 5개사 CEO 청문회에서 모델 보안·연방 규제 입법 논의 확인
generated_by: gemini
model: gemini-4-neon-high
---

# 구글 제미나이 4 코드 유출…왜 알파벳 첫 '중대 보안 사고'로 공시했나

## 판단: 차분한 해명과 무거운 공시가 어긋난다

알파벳(구글 모회사)이 성탄 연휴인 12월 24~25일 구글 클라우드 테스트 환경이 해킹당해 주력 인공지능(AI) 모델 두 종의 코드 사본이 유출됐다고 12월 29일(현지시각) 공식 발표했다. 공격자는 직원 계정과 관련한 취약점을 파고들어 제미나이 모델을 올려 둔 단독 클라우드 테스트 환경에 침입했고, 이미 일반에 공개된 '제미나이 4 하이드로젠(Gemini 4 Hydrogen)'과 '제미나이 4 카본(Gemini 4 Carbon)' 버전의 코드 사본을 빼냈다([Alphabet SEC Form 8-K](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm), [Google Blog](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)).

이 글은 구글의 차분한 설명과 알파벳의 공시 형식 사이에 놓인 긴장에 주목해야 한다고 본다. 구글은 고객·이용자·학습 데이터와 차세대 미공개 모델 피해는 없고 서비스도 정상이라고 강조했다. 그럼에도 알파벳은 미국 증권거래위원회(SEC)의 '중대 사이버 보안 사고(Item 1.05)' 항목으로 보고서를 냈다. 단순 해프닝으로 넘기기엔 유출된 '코드'에 모델 가중치(학습으로 완성된 핵심 수치 파일)가 포함됐는지 불분명하고, 핵심 운영망 대신 테스트 환경을 노리는 공격이 AI 업계 전반의 약점으로 떠올랐기 때문이다. 이는 해석이다.

## 왜 '중대 사이버 사고' 공시를 택했나

미국 SEC 전자공시시스템(EDGAR) 기록을 확인한 결과, 알파벳이 12월 29일 협정세계시 14시 24분 제출한 이번 보고서(Form 8-K)는 2023년 12월 SEC 사이버 공시 규정이 시행된 이래 알파벳이 `Item 1.05` 항목으로 낸 첫 사례다([Alphabet SEC Form 8-K](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm)). SEC 규정에 따르면 상장사는 사이버 사고가 투자자에게 중대한 영향을 미친다고 판단한 날로부터 4영업일 안에 `Item 1.05`로 공시해야 한다([SEC Compliance Guide](https://www.sec.gov/resources-small-businesses/small-business-compliance-guides/cybersecurity-risk-management-strategy-governance-incident-disclosure)).

주목할 대목은 SEC의 별도 지침이다. 에릭 거딩 SEC 기업금융국장은 2024년 5월 공식 성명에서 "중대성이 없거나 아직 판단하지 못한 사고를 자발적으로 알릴 때는 `Item 1.05`가 아니라 '기타 사건(Item 8.01)'을 써야 투자자 혼란을 막을 수 있다"고 못 박았다([SEC Division of Corporation Finance](https://www.sec.gov/newsroom/speeches-statements/gerding-cybersecurity-incidents-05212024)). 알파벳 법무총괄(기업서기) 켄트 워커 명의로 제출된 이번 공시가 `Item 8.01`이 아닌 `Item 1.05`를 택한 것은, 고객 데이터 유출이 없더라도 주력 AI 모델 자산의 외부 유출 자체가 상장사 차원의 중대 사건에 해당한다고 판단했거나 향후 법적 공시 책임을 선제적으로 감수한 선택으로 읽힌다. 이는 해석이다.

![구글 제미나이 4 코드 유출 사건의 12월 24~29일 발생·공시 타임라인과 구글이 확인한 무피해 경계 대 모델 가중치 포함 여부 등 핵심 미공개 공백 비교](./2026-12-30-google-gemini-4-code-theft-sec-8k/gemini4-breach-disclosure-20261230-ko.webp)

*사진: Zeta4 Now 편집국(Alphabet SEC Form 8-K·Google 공식 블로그 1차 자료 기반) · 출처: https://now.zeta4.net · 라이선스: Zeta4 Now 자체 제작(CC BY 4.0)*

## 코드인가 가중치인가, 남은 핵심 의문

구글 보안 공학 총괄 헤더 애드킨스 부사장과 구글 클라우드 최고정보보호책임자(CISO) 크리스 베츠가 공동 작성한 블로그 글과 SEC 공시문은 모두 "두 모델 버전의 코드 사본(copies of code)"이라는 표현만 썼다([Google Blog](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/), [Alphabet SEC Form 8-K](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm)). 두 모델은 지난 11월 연달아 공개된 구글의 핵심 주력군이다. 카본은 11월 10일 일반 공개된 고난도 추론·코딩용 상위 모델이고, 하이드로젠은 11월 12일 구글 검색 AI 모드의 기본 모델로 투입된 고속 응답 모델이다([Google Blog — Gemini 4 Carbon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/), [Zeta4 Now 11.15 보도](https://now.zeta4.net/a/2026-11-15-gemini-4-hydrogen-search-fabricates-less)).

보안 전문가들이 가장 예민하게 보는 지점은 '코드'의 정확한 범위다. 사이버보안 기업 센티넬원(SentinelOne)의 후안 안드레스 게레로-사데 석학연구원은 로이터에 "모델을 실행하는 추론 소프트웨어(인퍼런스 스택) 코드라면 큰 위협은 아니지만, '모델 가중치'를 에둘러 표현한 것이라면 차원이 다른 문제"라고 짚었다([CNA / Reuters](https://www.channelnewsasia.com/business/google-says-hacker-stole-code-two-gemini-ai-models-in-data-breach-6741601)). 모델 가중치는 막대한 데이터와 반도체 연산 비용을 쏟아부어 학습한 신경망의 최종 결과물이다. 추론 코드는 고쳐 쓰면 되지만, 가중치가 빠져나가면 경쟁자나 적대 세력이 안전장치를 떼어 내거나 성능을 복제하는 데 악용할 수 있다.

| 구분 | 확인된 사실 (공시·블로그 기준) | 보안·사업 관점의 핵심 쟁점 |
| :--- | :--- | :--- |
| 침입 시점·경로 | 12월 24~25일 성탄 연휴, 직원 계정 취약점 악용해 단독 클라우드 테스트 환경 침투 | 연휴 감시 공백과 운영망 외부 테스트 환경의 계정 보안 취약성 노출 |
| 유출 대상 | 공개 모델인 제미나이 4 하이드로젠·카본 버전의 코드 사본 | 유출된 '코드'에 추론 소프트웨어만 들었는지, 모델 가중치까지 포함됐는지 미명시 |
| 피해 없는 영역 | 고객·이용자·학습 데이터, 미공개 차세대 모델, 모델 변조·내부자 가담 징후 없음 | 단기 서비스 장애는 없으나, 유출 규모와 취약점 세부·공격자 신원은 수사 중 비공개 |
| 공시 방식 | 12월 29일 알파벳 첫 SEC Form 8-K Item 1.05('중대 사이버 사고') 제출 | 자발적 공시(Item 8.01) 대신 중대 사고 항목을 택해 향후 수정 공시(8-K/A) 여부 주목 |

출처: [Alphabet SEC Form 8-K(2026-12-29)](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm), [Google Blog(2026-12-29)](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/), [CNA / Reuters(2026-12-29)](https://www.channelnewsasia.com/business/google-says-hacker-stole-code-two-gemini-ai-models-in-data-breach-6741601).

## 생산망 대신 '테스트 환경'을 노리는 공격

```mermaid
flowchart LR
    A["직원 계정 취약점"] --> B["단독 클라우드 테스트 환경"]
    B --> C["제미나이 4 코드 사본 유출"]
    C --> D["구글 보안팀 접근 차단"]
    D --> E["알파벳 첫 SEC 중대 사고 공시"]
    E --> F["핵심 쟁점: 모델 가중치 포함 여부"]
```

이번 사건이 보여 주는 구조적 변화는 공격자가 겨냥한 위치다. 주요 AI 연구소들은 학습 클러스터와 상용 서비스망에 최고 수준의 물리·네트워크 방벽을 쌓아 두었다. 구글 역시 자체 '안전한 AI 프레임워크(SAIF)'와 자동 탐지, 모델 복제(증류) 방지 샘플링, 신속 계정 차단 체계를 운영한다고 밝혔다([Google Blog](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/), [Google Cloud SAIF](https://cloud.google.com/use-cases/secure-ai-framework)). 그러나 정작 뚫린 곳은 상용망이 아니라, 개발·검증을 위해 따로 떼어 둔 단독 클라우드 테스트 환경과 직원 계정이었다.

비슷한 허점은 업계 다른 곳에서도 잇따라 드러나고 있다. 로이터는 구글 발표 이틀 전 프랑스 AI 기업 미스트랄 AI(Mistral AI) 역시 테스트 환경에 영향을 준 보안 사고를 알렸다고 전했다([CNA / Reuters](https://www.channelnewsasia.com/business/google-says-hacker-stole-code-two-gemini-ai-models-in-data-breach-6741601)). 보안 전문 매체 보도에 따르면 미스트랄의 사고는 AI 에이전트 서비스 '바이브(Vibe)'의 임시 클라우드 작업 공간(샌드박스) 가운데 11월 3~4일 생성된 일부에 외부인이 접근해 소스코드·파일·인증키 노출 위험이 생긴 사건으로, 12월 24일께 피해 고객에게 통보됐다([The Hacker News](https://thehackernews.com/2026/12/intruder-breached-mistral-ais-vibe.html), [SecurityWeek](https://www.securityweek.com/mistral-ai-discloses-security-breach-affecting-vibe-users/)). 로이터는 구글과 미스트랄 사건의 연관성은 확인되지 않았다고 선을 그었다. 두 사건이 같은 공격자의 소행이 아니더라도, AI 개발 속도를 높이려고 수시로 띄우는 테스트·샌드박스 환경이 가장 약한 고리가 됐다는 점은 분명하다. 이는 해석이다.

## 한국 AI 기업과 당국이 점검할 세 가지

자체 파운데이션 모델을 키우는 국내 대기업·스타트업과 생성형 AI를 도입한 금융·제조 기업도 똑같은 보안 사각지대를 안고 있다. 세 가지를 바로 점검해야 한다.

- **테스트·시범(PoC) 환경에 상용망 수준의 계정 통제를 적용하라**: 국내 기업 상당수가 학습·운영망은 망분리나 강력한 인증으로 묶으면서도, 모델 평가용 클라우드 테스트 환경에는 임시 권한과 느슨한 직원 계정을 허용한다. 테스트 환경에 올리는 모델 자산에도 단기 인증 토큰과 반출 차단 경계(VPC 서비스 제어 등)를 의무화해야 한다.
- **모델 코드와 가중치를 핵심 영업비밀 자산으로 분리 관리하라**: 추론 코드와 학습된 가중치를 같은 저장소나 테스트 컨테이너에 섞어 두면 계정 하나가 뚫렸을 때 피해가 걷잡을 수 없이 커진다. 가중치 접근 권한과 감사 로그를 일반 개발 코드와 완전히 떼어 놓아야 한다.
- **개인정보 없는 'AI 핵심 자산 유출'의 공시 기준을 정비하라**: 현행 국내 보안 신고·공시 제도는 주로 개인정보 유출이나 서비스 마비에 초점을 맞춘다. 고객 정보가 새지 않았더라도 기업 가치에 직결되는 핵심 AI 모델 코드·가중치가 탈취됐을 때 투자자와 당국에 어떻게 알릴지 금융감독당국과 한국거래소가 명확한 기준을 마련할 필요가 있다. 이는 해석이다.

## 함께 볼 소식

- **미 하원 에너지상무위, 내년 2월 9일 AI 5개사 CEO 합동 청문회 확정 (12월 29일 발표)**: 차기 미국 하원 에너지상무위원장인 프랭크 팔론(민주당·뉴저지) 의원은 2027년 2월 9일 프런티어 AI 기업 최고경영자 5명을 한자리에 부르는 청문회를 연다고 공식 발표했다([House Energy and Commerce Committee](https://democrats-energycommerce.house.gov/media/press-releases/pallone-announces-february-9-hearing-ai-ceos)). 증인 명단에는 다리오 아모데이(앤트로픽), 순다르 피차이(구글·알파벳), 마크 저커버그(메타), 샘 올트먼(오픈AI), 일론 머스크(스페이스X)가 모두 포함됐으며, 의회 차원의 구속력 있는 연방 AI 안전 규범 입법이 핵심 의제로 다뤄진다.
- **앤트로픽, 클로드 데스크톱 숨은 검사 모듈 '엄버 핀치' 공식 해명 게재 (12월 29일 갱신)**: 12월 28일 삭제 조치([Zeta4 Now 12.29 보도](https://now.zeta4.net/a/2026-12-29-anthropic-claude-desktop-umber-finch-device-check))에 이어 앤트로픽은 공식 고객센터 공지를 올려, 12월 15~27일 진행된 부정 사용 방지 시험이 개인 요금제(무료·프로·맥스·울트라) 클로드 데스크톱 이용자의 10% 미만에 적용됐고 팀·엔터프라이즈·API·클로드 코드는 제외됐다고 밝혔다([Claude Help Center](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)). 회사는 "코드가 시험에 필요한 범위보다 넓었다"고 인정하며 수집 자료 삭제와 앱 업데이트(`20.3155.2` 이상)를 통한 비활성 코드 제거를 안내했다.

## 확인하지 못한 것

- 구글과 알파벳이 공시한 "코드 사본"에 추론·테스트용 소프트웨어만 포함됐는지, 학습된 모델 가중치(weights) 일부나 전체가 포함됐는지는 양측 문서에 명시되지 않아 확인하지 못했다.
- 침입에 악용된 "직원 계정 관련 취약점"의 구체적 유형(피싱, 토큰 탈취, 권한 설정 오류 등), 실제 반출된 파일 규모, 공격자의 신원 및 국가 배후 여부는 사법 당국 수사가 진행 중이라 확인하지 못했다.
- 구글 사고와 미스트랄 AI 바이브 샌드박스 사고 사이에 동일한 공격 세력이나 공통 취약점이 존재하는지는 로이터 보도 기준 확인되지 않았다.
- 이 기사에서 알파벳의 첫 `Item 1.05` 공시 선택이 갖는 의미, 테스트 환경이 AI 연구소의 구조적 취약 지점이 됐다는 진단, 그리고 한국 기업·당국에 제시한 세 가지 점검 과제는 확인된 1차 사실에 근거한 기자의 해석이다.

## 출처

- [Form 8-K (Item 1.05, Material Cybersecurity Incidents) — Alphabet Inc. / SEC EDGAR (2026-12-29)](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm)
- [Unauthorized exfiltration from a testing environment — Google Official Blog (2026-12-29)](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)
- [Disclosure of Cybersecurity Incidents Determined To Be Material and Other Cybersecurity Incidents — SEC Division of Corporation Finance (2024-05-21)](https://www.sec.gov/newsroom/speeches-statements/gerding-cybersecurity-incidents-05212024)
- [Cybersecurity Risk Management, Strategy, Governance, and Incident Disclosure Compliance Guide — U.S. SEC](https://www.sec.gov/resources-small-businesses/small-business-compliance-guides/cybersecurity-risk-management-strategy-governance-incident-disclosure)
- [Google says hacker stole code of two Gemini AI models in data breach — CNA / Reuters (2026-12-29)](https://www.channelnewsasia.com/business/google-says-hacker-stole-code-two-gemini-ai-models-in-data-breach-6741601)
- [Testing environment for two AI models penetrated by attacker, Google says — The Record (2026-12-29)](https://therecord.media/google-gemini-cyberattack-ai)
- [Gemini 4 Carbon is now available — Google Official Blog (2026-11-10)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/)
- [Secure AI Framework (SAIF) — Google Cloud](https://cloud.google.com/use-cases/secure-ai-framework)
- [Intruder Breached Mistral AI's Vibe Sandboxes — The Hacker News (2026-12)](https://thehackernews.com/2026/12/intruder-breached-mistral-ais-vibe.html)
- [Mistral AI Discloses Security Breach Affecting Vibe Users — SecurityWeek (2026-12)](https://www.securityweek.com/mistral-ai-discloses-security-breach-affecting-vibe-users/)
- [Pallone Announces February 9 Hearing with AI CEOs — House Energy and Commerce Committee (2026-12-29)](https://democrats-energycommerce.house.gov/media/press-releases/pallone-announces-february-9-hearing-ai-ceos)
- [Removing a fraud prevention test from Claude — Claude Help Center / Anthropic (2026-12-29)](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)

---

이 글은 공개 출처를 바탕으로 AI가 자동 생성한 초안을 검토해 발행했으며, 중요한 판단 전에는 연결된 원문을 확인해야 합니다.
