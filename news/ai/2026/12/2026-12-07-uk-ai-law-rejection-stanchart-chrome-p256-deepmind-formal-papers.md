---
title: 영국은 "규제할 기업 없다"며 AI 입법을 접었는데, 은행은 22시간 앱을 끄고 크롬은 웹 인증서 25%에 퇴출 시한을 박았다…국가가 멈춘 자리에서 인프라가 먼저 비상 브레이크를 밟았다
slug: 2026-12-07-uk-ai-law-rejection-stanchart-chrome-p256-deepmind-formal-papers
topic: ai
published_at: 2026-12-07T02:01:24+09:00
summary: 2026년 12월 6일 영국 산업통상장관은 MI6의 재앙 경고와 영국 AI보안연구소(AISI)의 '5시간 암호 테스트 돌파' 보고에도 프런티어 모델 접근권 상실을 우려해 신규 AI 규제법 제정을 거부했다. 같은 주말 스탠다드차타드는 추가 보안 통제를 위해 아시아·아프리카 디지털 뱅킹을 22시간 가까이 중단했고, 구글 크롬은 2027년 3월 15일 웹 TLS 인증서의 약 25%가 걸린 P-256 CA 키 차단을 예고했으며, 딥마인드는 NeurIPS 2026 개막에 맞춰 Lean 4 논문 24,205편을 공개했다. 이 글은 국가 입법이 멈춘 자리에서 브라우저·금융망·기계검증 인프라가 먼저 강제 규칙을 집행하는 '국가 없는 사실상 규제' 국면이 열렸다고 본다. 한국도 12월 15일 발급 경계와 3월 15일 크롬 차단 시한을 기준으로 공공·금융 인증서 체인을 즉시 점검해야 한다.
tags:
  - 글로벌AI브리핑
  - 영국AI규제
  - 조너선레이놀즈
  - 스탠다드차타드
  - 크롬P256
  - 양자내성암호
  - 구글딥마인드
  - FormalPapers
  - NeurIPS2026
  - AI거버넌스
generated_by: gemini
model: gemini-4-neon-high
updated_at: 2026-12-16T09:25:00+09:00
tracking:
  status: ongoing
  last_update:
    at: 2026-12-16T09:25:00+09:00
    note: 12월 15일 크롬 P-256 90일 발급 경계 전후 4대 브라우저·OS 전면 합류 및 GTS·Sectigo·ZeroSSL·DigiCert 전환 현황 반영
  checkpoints:
    - date: 2027-01-16
      note: 애플 루트 프로그램 P-256 CA 서명 전면 금지(1월 15일) 및 Google Trust Services MTC 테스트 엔드포인트·P-384 중간 CA 전환 확인
    - date: 2027-03-16
      note: 구글 크롬·마이크로소프트 엣지·파이어폭스·애플 ECDSA P-256 CA 키 차단(3월 15일 00:00 UTC) 시행 및 웹·금융 영향 확인
    - date: 2027-06-30
      note: 영국 G20 의장국 AI 국제 거버넌스 의제 구체화 및 UK AISI 프런티어 모델 출시 전 접근권 유지 여부 확인
---

# 영국은 "규제할 기업 없다"며 AI 입법을 접었는데, 은행은 22시간 앱을 끄고 크롬은 웹 인증서 25%에 퇴출 시한을 박았다…국가가 멈춘 자리에서 인프라가 먼저 비상 브레이크를 밟았다

## 판단: 국가가 '프런티어 접근권'을 인질로 잡혀 입법을 멈추는 사이, 브라우저·글로벌 은행·형식증명 인프라가 먼저 비상 브레이크와 새 검증 규칙을 일방 가동했다

2026년 12월 5~6일(현지시각) 주말, 런던과 싱가포르, 실리콘밸리, 그리고 제40회 NeurIPS 2026이 막을 올린 호주 시드니에서는 AI 시대의 진짜 통제권이 어디로 이동했는지 보여 주는 사건 세 건이 동시에 맞물렸다. 먼저 12월 6일(일) **조너선 레이놀즈(Jonathan Reynolds)** 영국 산업통상장관은 BBC *Sunday with Laura Kuenssberg*와 Sky News에 연이어 출연해, 바로 전날 영국 해외정보국(MI6) 국장이 AI의 "잠재적 재앙 위험"을 경고하고 영국 AI보안연구소(AISI)가 **OpenAI의 신규 도구 두 종이 1년 뒤에나 넘을 것으로 예상했던 최고 난도 암호 테스트를 불과 5시간 만에 돌파했다**고 보고했음에도 신규 AI 규제법 제정 요구를 공식 거부했다([The Guardian](https://www.theguardian.com/technology/2026/dec/06/business-secretary-jonathan-reynolds-rejects-calls-new-uk-law-regulate-ai), [HuffPost UK](https://www.huffingtonpost.co.uk/entry/ai-human-extinction-business-secretary_uk_6b153ad7e4b0113c43ab6cb2)). 바로 같은 주말(12월 5일 오후~6일 오후), 런던 본사 글로벌 은행 **스탠다드차타드(Standard Chartered)**는 "추가 사이버보안 통제" 도입을 이유로 **싱가포르·홍콩·인도·파키스탄·케냐·나이지리아·보츠와나** 등 아시아·아프리카 다수 시장에서 인터넷·모바일 뱅킹을 전격 중단했고, 싱가포르에서는 거의 **22시간** 만에 모바일 앱부터 단계 복구에 들어갔다([Reuters/Euronext](https://live.euronext.com/en/financial-news/standard-chartered-temporarily-suspends-digital-banking-services-some-markets-amid), [The Straits Times](https://www.straitstimes.com/singapore/standard-chartered-singapores-mobile-service-resumes-but-online-banking-remains-unavailable)). 그 배후에는 미 의회도 영국 의회도 통과시키지 못한 강제 명령, 즉 **구글 크롬 루트 프로그램(Chrome Root Program)**이 **2027년 3월 15일 00:00 UTC**부터 **크롬 신뢰 미만료 TLS 인증서의 약 25%**가 걸린 **ECDSA P-256 CA 키**를 전면 차단하기로 못 박고 모질라·마이크로소프트까지 보조를 맞춘 브라우저발 암호 강제 퇴출 시계가 돌고 있다([Chrome Root Program CCADB 공지](https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o), [Mozilla Blog](https://blog.mozilla.org/en/mozilla/post-quantum-transition/)). 한편 12월 6일 시드니에서 개막한 **NeurIPS 2026**에 맞춰 **구글 딥마인드(Google DeepMind)**는 AI가 자율 생성해 Lean 4 커널을 `sorry` 없이 통과시킨 수학·컴퓨터과학 논문 **24,205편**(코드 2억 6,091만 줄) 규모의 **`formal-papers`와 `PaperLib`**을 GitHub에 공개하면서도, 공식 카탈로그 기준 **79.0%(19,133편)**에 형식화 비고가 붙어 있다며 "기계 검증 통과가 원논문 의미 보존을 뜻하지 않는다"고 경고했다([Google DeepMind formal-papers GitHub](https://github.com/google-deepmind/formal-papers), [Formal Papers overview.json](https://google-deepmind.github.io/formal-papers/data/overview.json)).

외신 다수는 이를 영국 내각의 규제 노선 갈등, 대형 은행의 주말 전산 장애, 브라우저 인증서 정책 변경, 딥마인드의 오픈소스 수학 저장소 공개로 각기 따로 전했다. 이 글의 판단은 다르다. 네 장면을 한 축에 꿰어 보면 **"정부가 AI 법을 만들지 못해 세상이 무규제 공백에 놓였다"는 통념이 틀렸음**이 드러난다. **첫째, 프런티어 AI 연구소를 자국 영토에 두지 못한 국가는 '최첨단 모델 접근권 상실'이라는 인질 구조에 묶여 스스로 법정 규제를 포기하고 있다.** 영국의 선택은 규제 철학의 승리가 아니라, 미국 프런티어 랩의 사전 평가 접근권을 잃지 않기 위한 비대칭 타협이다. **둘째, 국가 입법이 멈춘 자리에서는 브라우저 루트 스토어와 글로벌 은행 본사 같은 핵심 민간 인프라가 의회 승인 없이 '100일 시한 강제 차단'과 '22시간 예방적 셧다운'이라는 훨씬 직접적인 비상 브레이크를 밟고 있다.** **셋째, AI의 수학·형식추론 역량이 공격(5시간 암호 테스트 돌파)과 검증(24,205편 자율 형식증명) 양쪽에서 인간 심사 속도를 압도하면서, 이제는 '기계가 통과시킨 증명'마저 인간이 다시 의미 검증을 해야 하는 역설이 본격화됐다.** 이상은 12월 4~6일 공개된 공식 공지·GitHub 메타데이터·각국 정부 및 금융당국 발표와 외신 보도에 근거한 이 글의 해석이다.

## 주말 48시간에 교차한 세 축: 영국의 입법 거부, 은행·브라우저의 비상 브레이크, 딥마인드 24,205편 형식증명

12월 5~6일 사이 확인된 1차 문서와 핵심 수치를 나란히 배치하면, 국가의 규제 후퇴와 민간 인프라의 선제 강제 조치가 얼마나 정반대 방향으로 엇갈렸는지 한눈에 드러난다.

| 축 | 주체 및 1차 출처 (2026.12.04~12.06) | 확인된 핵심 수치·사실 | 구조적 함의 |
|---|---|---|---|
| 국가 입법 포기 vs 접근권 인질 | 영국 조너선 레이놀즈 산업통상장관 · UK AISI (12.06) | BBC·Sky News서 신규 AI 규제법 공식 거부("규제할 기업 없는데 법 만들면 프런티어 접근권 상실"); 9월 의회 인권합동위 100쪽 보고서의 법정 기구 설립 권고 사실상 배제; 최근 AISI 보고서서 **OpenAI 신규 도구 2종이 1년 예상 최고 난도 암호 테스트를 5시간 만에 돌파** | 안보·정보 수장(MI6)과 총리의 경고에도 프런티어 랩 미보유 국가는 미국발 사전 접근권 단절을 우려해 독자 입법을 접음 |
| 금융망 예방적 셧다운 | 스탠다드차타드 · 싱가포르 통화청(MAS) (12.05~12.06) | 12월 5일 오후~6일 오후 싱가포르·홍콩·인도·파키스탄·케냐·나이지리아·보츠와나 등 아시아·아프리카 인터넷·모바일 뱅킹 전격 중단; 싱가포르 **약 22시간** 만에 모바일 앱부터 단계 복구(온라인 지연); MAS "그룹 차원 **추가 사이버보안 통제** 도입" 확인; 구체적 패치 내용 비공개 | 암호·AI 사이버 위협 경보 국면에서 글로벌 은행이 고객 불편을 감수하고 다국적 디지털 채널을 일괄 차단하는 예방적 비상운용이 현실화 |
| 브라우저발 강제 암호 퇴출 | 구글 크롬 루트 프로그램(CCADB 12.04) · 모질라(12.03) · MS 엣지 | 크롬 **2027년 3월 15일 00:00 UTC**부터 **ECDSA P-256 CA 키** 체인 전면 차단; 12월 2일 기준 하위 CA **약 330개**·루트 **3개**(8개 CA 소유자), 크롬 신뢰 미만료 TLS 인증서의 **약 25%** 해당; **12월 15일 이후** P-256 CA 발급 90일 인증서는 만료 전 차단; **"새 정보 나오면 기한 단축·짧은 예고 가능"** 경고 | 어느 의회도 통과시키지 못한 암호 퇴출 명령을 브라우저 사업자가 단 100일 시한으로 전 세계 웹의 4분의 1에 사실상 강제 |
| AI 자율 형식증명의 양면성 | 구글 딥마인드 `formal-papers` · `PaperLib` (12.06 09:29 UTC 빌드) · NeurIPS 2026 개막(12.06) | Lean 4(`v4.36.0`) 커널 `sorry` 없이 통과한 논문 **24,205편**(코드 **1억 8,099만 8,880줄**) + `PaperLib` **84,032모듈**(코드 **7,991만 1,532줄**), 총 선언 **1,248만 9,984개**, `megatheorem` 사설 공리 **3,579개**; 표준 공리 단독(비고 없음) **5,053편(20.9%)** 대 형식화 비고 부착 **19,133편(79.0%)** | AI가 수학·CS 문헌을 수억 줄 규모로 기계검증하는 시대가 열렸지만, 커널 통과와 원논문 의미 보존 사이의 거대한 검증 격차를 스스로 노출 |

출처: [The Guardian (2026-12-06)](https://www.theguardian.com/technology/2026/dec/06/business-secretary-jonathan-reynolds-rejects-calls-new-uk-law-regulate-ai), [HuffPost UK (2026-12-06)](https://www.huffingtonpost.co.uk/entry/ai-human-extinction-business-secretary_uk_6b153ad7e4b0113c43ab6cb2), [Reuters/Euronext (2026-12-06)](https://live.euronext.com/en/financial-news/standard-chartered-temporarily-suspends-digital-banking-services-some-markets-amid), [The Straits Times (2026-12-06)](https://www.straitstimes.com/singapore/standard-chartered-singapores-mobile-service-resumes-but-online-banking-remains-unavailable), [Chrome Root Program CCADB 공지 (2026-12-04)](https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o), [Mozilla Blog (2026-12-03)](https://blog.mozilla.org/en/mozilla/post-quantum-transition/), [Google DeepMind formal-papers GitHub](https://github.com/google-deepmind/formal-papers), [Formal Papers overview.json (2026-12-06)](https://google-deepmind.github.io/formal-papers/data/overview.json).

## 5시간 만에 뚫린 영국 AISI 암호 테스트와 레이놀즈의 입법 거부: '접근권 인질'에 갇힌 중견국의 딜레마

바로 하루 전인 12월 5일 도하 포럼에서 블레이즈 메트레웰리(Blaise Metreweli) 영국 MI6 국장이 "광범위하고 복합적인 사이버 혼란"과 "임박한 재귀적 자기개선"을 경고하며 실리콘밸리부터 상하이까지 출시 전 독립 평가 문호 개방을 촉구했을 때([12월 6일 기사](https://now.zeta4.net/a/2026-12-06-ai-crypto-flaws-nvidia-control-weakness-mi6-apollo-governance)), 영국 안팎에서는 마침내 영국 정부가 AI 규제 법안을 부활시킬 것이라는 관측이 번졌다. 앞서 앤디 버넘(Andy Burnham) 영국 총리도 의회 위원회에서 AI가 심각한 피해를 일으킬 수 있는 "티핑 포인트(tipping point)"에 도달했고 최근 영국 노동연금부(DWP)에 대한 사이버공격이 AI를 동원해 이뤄졌다고 밝혔으며, 12월 4일에는 찰스 3세 국왕이 버킹엄궁 정상회의에서 "인류를 위협하지 않도록 할 시간이 거의 남지 않았다"고 경고했기 때문이다([The Guardian](https://www.theguardian.com/technology/2026/dec/06/business-secretary-jonathan-reynolds-rejects-calls-new-uk-law-regulate-ai), [HuffPost UK](https://www.huffingtonpost.co.uk/entry/ai-human-extinction-business-secretary_uk_6b153ad7e4b0113c43ab6cb2)).

그러나 12월 6일(일) 아침 영국 정부의 공식 답변은 정반대였다. 조너선 레이놀즈 산업통상장관은 BBC *Sunday with Laura Kuenssberg*에 출연해 **신규 AI 규제법 제정은 "역효과(counterproductive)"**라며 선을 그었다([The Guardian](https://www.theguardian.com/technology/2026/dec/06/business-secretary-jonathan-reynolds-rejects-calls-new-uk-law-regulate-ai)). 그가 내놓은 발언은 AI 지정학의 민낯을 그대로 드러냈다.

- **"규제할 기업 없는 규제법은 역효과"**: 레이놀즈 장관은 "규제·법적 조치를 취했다가 그 결과 프런티어 모델에 대한 접근권을 잃는다면 역효과"라며 **"규제할 기업도 없으면서 규제 제도를 제안하는 나라들은, 모든 플레이어를 다 갖고 있으면서 규제가 없는 것만큼이나 나쁘다"**고 말했다([The Guardian](https://www.theguardian.com/technology/2026/dec/06/business-secretary-jonathan-reynolds-rejects-calls-new-uk-law-regulate-ai)). 프런티어 개발이 미국에서 먼저 일어나고 시차를 두고 중국이 뒤따르는 현실에서 어느 한 나라가 단독 입법으로 해결할 수 없다는 논리다([The Guardian](https://www.theguardian.com/technology/2026/dec/06/business-secretary-jonathan-reynolds-rejects-calls-new-uk-law-regulate-ai)).
- **의회 권고와 전임 총리 공약의 사실상 폐기**: 영국 의회 인권합동위원회(Joint Committee on Human Rights)는 지난 9월 100쪽 보고서로 법정 근거를 갖춘 단일 독립 AI 감독기구 신설을 촉구했고, 전임 키어 스타머(Keir Starmer) 총리도 2024년 "적절한 AI 입법"을 약속했지만 올해 국왕 연설(King's Speech)에서는 아예 빠졌다([The Guardian](https://www.theguardian.com/technology/2026/dec/06/business-secretary-jonathan-reynolds-rejects-calls-new-uk-law-regulate-ai)). 레이놀즈 장관은 Sky News에서 스카이프 공동창업자이자 앤트로픽 투자자인 얀 탈린(Jaan Tallinn)의 "행동하지 않으면 수년 내 인류 멸종" 발언을 두고 **"과장된(hyperbolic)"** 언급이라며 진화에 나섰다([HuffPost UK](https://www.huffingtonpost.co.uk/entry/ai-human-extinction-business-secretary_uk_6b153ad7e4b0113c43ab6cb2)).
- **진짜 속내 — UK AISI의 '5시간 암호 돌파'와 미국 접근권 단절 공포**: *가디언*이 전한 영국 정부 관료들의 속내는 더욱 적나라하다. 관료들은 EU AI법처럼 입법하면 법이 통과될 즈음 기술이 이미 앞서가 버린다는 이유와 함께, **독자 규제 기구를 세울 경우 미국 측이 영국 AI보안연구소(AISI)의 최첨단 모델 출시 전(pre-release) 접근권을 끊을 수 있다**고 우려하고 있다([The Guardian](https://www.theguardian.com/technology/2026/dec/06/business-secretary-jonathan-reynolds-rejects-calls-new-uk-law-regulate-ai)). 정작 같은 보도에서 드러난 최근 AISI 평가 결과는 **OpenAI의 신규 도구 두 종이 AISI 최고 난도 암호 테스트를 불과 5시간 만에 깼으며, 이는 AISI가 1년 동안은 어떤 모델도 넘지 못하리라 예상했던 문턱**이었다([The Guardian](https://www.theguardian.com/technology/2026/dec/06/business-secretary-jonathan-reynolds-rejects-calls-new-uk-law-regulate-ai)).

이 글은 이 대목에서 영국 모델—나아가 미국·중국 이외 모든 선진국—이 빠진 **'접근권 인질의 역설'**을 본다. 1년짜리 암호 난제를 5시간 만에 뚫는 모델의 위험을 가장 먼저 확인한 국가 평가기관(UK AISI)을 보유하고도, 정작 그 평가 접근권이 미국 정부와 미국 기업들의 자발적 협조에 매여 있기 때문에 구속력 있는 법을 만들지 못하는 구조다. 레이놀즈 장관이 같은 인터뷰에서 자신의 지역구(스탤리브리지)에도 데이터센터를 유치하겠다며 "국가안보와 보건(NHS)의 핵심 데이터를 영국 안에 보관해야 한다"고 강조한 장면은([The Guardian](https://www.theguardian.com/technology/2026/dec/06/business-secretary-jonathan-reynolds-rejects-calls-new-uk-law-regulate-ai)), 물리적 데이터 주권은 외치면서 프런티어 모델의 규범 주권은 내년 영국 G20 의장국 외교 테이블로 미뤄 둔 중견국의 한계를 압축해 보여 준다.

## 스탠다드차타드 22시간 셧다운과 크롬의 '3월 15일 P-256 퇴출': 의회 대신 인프라가 집행한 비상 명령

영국 장관이 "법을 만들어 위험을 없앨 수는 없다"고 말한 바로 그 주말, 글로벌 금융망과 인터넷 보안 인프라에서는 의회 입법보다 훨씬 가혹하고 즉각적인 '현장 강제 조치'가 현실이 됐다.

먼저 **스탠다드차타드(Standard Chartered)**의 다국적 디지털 뱅킹 중단 사태다. 싱가포르 현지시각 12월 5일 오후 2시경 서비스 장애를 처음 공지한 스탠다드차타드는 **싱가포르·홍콩·인도·파키스탄·케냐·나이지리아·보츠와나** 등 아시아·아프리카 다수 시장에서 인터넷 뱅킹과 모바일 앱을 동시에 멈춰 세웠다([Reuters/Euronext](https://live.euronext.com/en/financial-news/standard-chartered-temporarily-suspends-digital-banking-services-some-markets-amid), [The Straits Times](https://www.straitstimes.com/singapore/standard-chartered-singapores-mobile-service-resumes-but-online-banking-remains-unavailable)). 단순 전산 고장이 아니었다. **싱가포르 통화청(MAS)** 대변인은 12월 6일 *스트레이츠 타임스* 질의에 **"스탠다드차타드 그룹이 다수 시장에 걸쳐 추가 사이버보안 통제(additional cybersecurity controls)를 도입하기로 결정함에 따라 싱가포르 법인이 12월 5일 인터넷·모바일 뱅킹 일시 중단을 당국에 통보했다"**고 공식 확인했으며, MAS는 중단 경위와 근본 원인을 밀착 추적 중이라고 밝혔다([The Straits Times](https://www.straitstimes.com/singapore/standard-chartered-singapores-mobile-service-resumes-but-online-banking-remains-unavailable)). 싱가포르에서는 거의 **22시간**이 지난 12월 6일 정오~오후 1시 17분경 모바일 앱부터 단계 복구가 시작됐으나 온라인 뱅킹은 중단이 이어졌고, 고객들은 해외 송금과 카드 명세서 조회가 막혀 지점·콜센터·ATM으로 우회해야 했다([The Straits Times](https://www.straitstimes.com/singapore/standard-chartered-singapores-mobile-service-resumes-but-online-banking-remains-unavailable)). 스탠다드차타드는 로이터에 "예방 조치(precaution)"와 "단계적이고 조율된 복구"만 확인했을 뿐 구체적 보안 조치 내용은 끝내 공개하지 않았으나([Reuters/Euronext](https://live.euronext.com/en/financial-news/standard-chartered-temporarily-suspends-digital-banking-services-some-markets-amid)), 12월 6일 *파이낸셜 타임스(FT)* 보도 요약은 이번 중단이 AI·양자컴퓨팅 발전에 따른 암호 취약성 경고와 규제 당국의 압박 속에 글로벌 은행들이 보안·암호 체계를 예정보다 앞당겨 개편하는 국면에서 발생했다고 짚었다([Financial Times](https://www.ft.com/content/2b2fa36c-8213-40f1-bda6-bd3b86f4af33)).

금융권이 주말 22시간을 걸어 잠글 정도로 긴박해진 배경에는, 12월 2일 미 국가안보국(NSA)·CISA·백악관 국가사이버국장실(ONCD)의 양자내성암호(PQC) 전환 촉구 경보와 12월 5일 OpenAI·앤트로픽의 미공개 암호 취약점 공동 시인에 이어 **웹 브라우저 진영이 실제로 꺼내 든 '강제 차단 캘린더'**가 있다([12월 6일 기사](https://now.zeta4.net/a/2026-12-06-ai-crypto-flaws-nvidia-control-weakness-mi6-apollo-governance)). **구글 크롬 루트 프로그램(Chrome Root Program)**이 12월 4일 CCADB 공개 메일링리스트에 올린 원문 공지는 전 세계 웹·금융 서버 운영자에게 사실상의 최후통첩을 보냈다([Chrome Root Program CCADB 공지](https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o)).

- **2027년 3월 15일 00:00 UTC 전면 차단**: 크롬은 이날부터 루트·하위 인증기관(CA)·교차 인증서 가운데 어느 하나라도 **ECDSA P-256 CA 키**에 의존하는 모든 TLS 서버 인증서 체인을 차단한다([Chrome Root Program CCADB 공지](https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o)).
- **전 세계 웹 인증서의 4분의 1이 대상**: 12월 2일 기준 크롬이 신뢰하는 하위 CA 약 **330개**와 크롬 루트 스토어의 루트 CA **3개**(총 **8개 CA 소유자** 운영)가 P-256 키를 사용하며, 이는 **크롬이 신뢰하는 미만료 TLS 인증서 전체의 약 25%**를 차지한다([Chrome Root Program CCADB 공지](https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o)). 크롬은 12월 3일 해당 CA들에 즉각 P-256 발급을 중단하고 CNSA 1.0 기준인 **P-384 또는 RSA 3072비트 이상** 체인으로 옮기라고 통보했으며, **2026년 12월 15일 이후** P-256 CA에서 발급되는 90일 유효 인증서는 만료 전에 크롬에서 작동이 끊긴다고 못 박았다([Chrome Root Program CCADB 공지](https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o)).
- **"더 앞당기고 예고도 줄일 수 있다"는 이례적 경고**: 크롬은 이번 공지에서 "새 정보가 나오면 **이 날짜를 더 앞당기거나, 구독자(단말 서버) 인증서를 포함해 추가 알고리즘·키 크기를 통상보다 짧은 예고로 제한할 수 있다**"며 CA 소유자들에게 신규 발급 CA를 신속히 반복 교체할 민첩성(CA agility)을 준비하라고 요구했다([Chrome Root Program CCADB 공지](https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o)). 또한 웹 운영자에게 서버 자체 키도 P-256에서 이탈하고 하이브리드 양자내성 키 교환(`X25519MLKEM768`)을 도입하라고 권고하는 한편, 양자내성 HTTPS를 위한 **머클 트리 인증서(Merkle Tree Certificates, MTCs)** 전환 일정도 앞당기겠다고 밝혔다([Chrome Root Program CCADB 공지](https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o)).
- **모질라·마이크로소프트의 동조**: 앞서 **모질라(Mozilla)**는 12월 3일 공식 블로그에서 "NSA의 '즉각 전환' 권고를 뒷받침하는 발견의 실체는 공개되지 않았지만, 널리 쓰이는 비대칭 암호 체계 최소 한 종이 자원이 풍부한 행위자의 사정권에 들어왔을 수 있다고 가정한다"며 파이어폭스의 양자내성 전환 가속과 임시 보호 조치를 선언했다([Mozilla Blog](https://blog.mozilla.org/en/mozilla/post-quantum-transition/)). **마이크로소프트 엣지(Microsoft Edge)** 개발팀 역시 12월 4일 같은 **2027년 3월 15일** 시한의 양자내성 인증서 변경 계획을 공지하며 브라우저 양대 엔진의 보조를 맞췄다([Microsoft Edge Blog](https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/)).

이 글은 이 구도를 **'입법 없는 강제 규범의 탄생'**으로 본다. 영국 의회도 미국 의회도 암호 전환 강제법을 통과시키지 못했지만, 전 세계 브라우저 점유율을 쥔 크롬·엣지·파이어폭스가 루트 신뢰 정책 한 줄로 단 100일짜리 퇴출 시한을 걸자 전 세계 CA와 은행·기업은 법령보다 훨씬 강하게 복종할 수밖에 없게 됐다. 국가가 '접근권'을 걱정하며 주저하는 사이, 인터넷 인프라 독점 사업자가 사실상의 글로벌 보안 입법자 역할을 대행하고 있는 것이다.

**[2026년 12월 16일 추적 반영 — 12월 15일 90일 발급 경계 전후 4대 루트 스토어 전면 합류와 주요 CA 전환 완료]** 크롬의 12월 15일 실질 발급 경계를 전후해 브라우저·OS 4대 진영과 주요 인증기관(CA)의 대응이 일제히 실행 단계에 들어갔다. 먼저 **애플(Apple)**은 12월 10일 발효된 루트 프로그램 정책(v2.1)에서 신규 P-256 하위 CA 서명을 즉시 금지하고 **2027년 1월 15일**부터는 P-256 CA 키로 구독자·사전인증서에 서명하는 행위 자체를 전면 금지한 뒤 3월 15일 모든 트러스트 용도를 차단하기로 못 박았다([Apple Root Program Policy](https://github.com/apple/apple-root-program/blob/main/policy.md)). **모질라(Mozilla)**도 12월 11일 `dev-security-policy` 공지를 통해 2027년 3월 15일 파이어폭스의 P-256 CA 차단을 공식화했고([Mozilla dev-security-policy](https://groups.google.com/a/mozilla.org/g/dev-security-policy/c/Hz2eddjL68c)), **구글 크롬**은 12월 11일 공식 블로그를 갱신해 이번 차단이 크롬 루트 스토어에 연결된 공개 TLS 체인에 한정되며 로컬 사설 PKI는 대상이 아님을 명확히 했다([Google Security Blog](https://blog.google/security/keeping-https-connections-safe-in-chrome/)). 주요 CA 전환도 경계선 전에 분기됐다. 인증서 투명성 로그(CT) 집계에 따르면 11월 신규 TLS 인증서 6억 2,930만 건 중 27.5%를 76개 P-256 CA가 서명했는데([ctlogs.dev](https://ctlogs.dev/blog/post-quantum-tls-certificates)), **섹티고(Sectigo)**와 자매 브랜드 **제로SSL(ZeroSSL)**은 **12월 14일**을 기점으로 신규·갱신·재발급 ECC TLS 인증서를 모두 신규 **P-384 발급 CA**(`ZeroSSL ECC DV SSL CA 3` 등)로 전환하고 기존 P-256 발급 CA(`CA 2`) 신규 발급을 종료했다([Sectigo](https://www.sectigo.com/resource-library/december-14-update-deprecation-of-ecc-p-256-issuing-cas), [ZeroSSL](https://zerossl.com/p/ssl-in-late-2026)). **구글 트러스트 서비스(GTS)**는 P-256 중간 CA(`WE1`·`WE2` 등) 발급 인증서의 기본·최대 유효기간을 12월 12일 이전 **90일에서 60일로 단축**해 12월 15일 이후 발급분도 3월 15일 전 자연 만료되도록 조치하고, 12월 7일 주간부터 ML-DSA ACME 계정키를 프로덕션에 적용하는 한편 2027년 1월 머클 트리 인증서(MTC) 테스트 엔드포인트 개시와 3월 15일 전 P-256 중간 CA 전면 폐지를 예고했다([GTS Lifetime Update](https://developers.google.com/public-key-infrastructure/updates/december2026-ecdsa-certificate-lifetime), [GTS Roadmap](https://developers.google.com/public-key-infrastructure/updates/december2026-issuing-ca-defaults), [GTS ML-DSA](https://developers.google.com/public-key-infrastructure/updates/december2026-mldsa-account-keys)). 반면 **디지서트(DigiCert)**는 기본 P-384·RSA 공개 TLS 체인이 크롬 차단 영향 대상이 아님을 공식 확인했고([DigiCert](https://www.digicert.com/news/nsa-call-to-accelerate-post-quantum-migration)), 기존 ECDSA 인프라가 P-384 기반인 **렛츠인크립트(Let's Encrypt)** 측과 연동되는 **Certbot**도 12월 8일 5.11.0 버전에서 기본 ECDSA 곡선을 P-384로 전환했다([ctlogs.dev](https://ctlogs.dev/blog/post-quantum-tls-certificates)). 이로써 '브라우저 루트 정책이 10일 만에 글로벌 웹 암호 체계를 실무 전환시키는' 인프라 강제 규범의 위력이 수치와 일정으로 입증됐다.

![2026년 12월 4~6일 1차 공식 문서와 공지에서 확인된 세 핵심 지표를 정리한 도표. 상단 좌측은 구글 크롬 P-256 CA 키 퇴출 대상인 미만료 TLS 인증서 약 25%(하위 CA 약 330개, 루트 3개)와 2027년 3월 15일 이전 자연 만료 예정 99% 이상 비중을, 상단 우측은 UK AISI 예상 1년(약 8,760시간) 대비 OpenAI 신규 도구 2종의 5시간 암호 테스트 돌파와 스탠다드차타드 싱가포르 약 22시간 모바일 복구 소요를 로그 스케일로 비교했다. 하단은 2026년 12월 6일 09:29 UTC 빌드 기준 구글 딥마인드 Formal Papers 공식 카탈로그 24,205편의 검증 등급 분포(표준 공리 단독·비고 없음 5,053편 20.9%, megatheorem 단독 19편 0.1%, 형식화 정오 비고 1,234편 5.1%, 반례·가정 조정 비고 17,899편 73.9%)를 보여 준다.](./2026-12-07-uk-ai-law-rejection-stanchart-chrome-p256-deepmind-formal-papers/infrastructure-governance-metrics.webp)

*사진: Zeta4 Now 제작(Chrome Root Program CCADB 공지 2026.12.04, The Guardian 2026.12.06, The Straits Times 2026.12.06, Google DeepMind Formal Papers overview.json 2026.12.06 09:29 UTC 수치 기반 도표) · 출처: https://google-deepmind.github.io/formal-papers/data/overview.json · 라이선스: Zeta4 Now 자체 제작*

## NeurIPS 2026 시드니 개막과 딥마인드 `Formal Papers` 24,205편의 역설: 커널 통과 100% 뒤에 숨은 '79.0% 비고'

같은 12월 6일, 호주 시드니 국제컨벤션센터(ICC Sydney)를 아시아·태평양 거점으로 애틀랜타·파리와 동시에 막을 올린 제40회 **NeurIPS 2026** 현장([NeurIPS 2026](https://neurips.cc/), [Google Research](https://research.google/conferences-and-events/google-at-neurips-2026-sydney/))에서는 AI 수학·추론 능력의 또 다른 얼굴이 공개됐다. 바로 **구글 딥마인드(Google DeepMind)**가 12월 5일 밤부터 6일 오전 사이 GitHub에 배포하고 12월 6일 09:29 UTC에 공식 카탈로그를 빌드한 초대형 형식증명 프로젝트 **`formal-papers`와 공유 라이브러리 `PaperLib`**이다([Google DeepMind formal-papers GitHub](https://github.com/google-deepmind/formal-papers), [Formal Papers Atlas](https://google-deepmind.github.io/formal-papers/)).

일부 해외 기술 블로그가 "약 2만 8,000편"으로 전한 것과 달리, 이 글이 딥마인드 공식 카탈로그 정본(`data/overview.json`, `2026-12-06T09:29:09Z` 빌드)을 직접 확인한 결과 공개 허용 목록(allowlist) 기준 수치는 다음과 같다([Formal Papers overview.json](https://google-deepmind.github.io/formal-papers/data/overview.json)).

- **규모**: **Lean 4(`v4.36.0`)** 컴파일러가 미완성 표시(`sorry`) 없이 검증을 통과시킨 공개 라이선스(CC BY·CC0·MIT·Apache 2.0·퍼블릭 도메인) 수학·컴퓨터과학 논문 **24,205편**(코드 **1억 8,099만 8,880줄**)이 시대별 저장소(`formal-papers-2026` 4,746편, `2025` 4,146편, `2024` 3,976편 등 실제 수록 23개 저장소, 전체 저장소 구조 43개)에 나뉘어 올라갔다([Formal Papers overview.json](https://google-deepmind.github.io/formal-papers/data/overview.json), [Google DeepMind formal-papers GitHub](https://github.com/google-deepmind/formal-papers)). 이를 떠받치는 공유 라이브러리 `PaperLib`은 **84,032개 모듈**(코드 **7,991만 1,532줄**)이며 전체 선언 수는 **1,248만 9,984개**에 이른다([Formal Papers overview.json](https://google-deepmind.github.io/formal-papers/data/overview.json)).
- **사설 공리 우회(`megatheorem`)**: 최신 논문이 인용하는 배경 이론이 아직 Mathlib 등에 없는 경우, 딥마인드는 이를 사설 Lean 공리(`@[megatheorem]`)로 선언해 의존성을 추적하는 구조를 도입했다([Google DeepMind formal-papers GitHub](https://github.com/google-deepmind/formal-papers)). 공식 카탈로그에 등록된 미증명 `megatheorem` 선언은 **3,579개**다([Formal Papers overview.json](https://google-deepmind.github.io/formal-papers/data/overview.json)).
- **결정적 내역 — 79.0%에 붙은 '형식화 비고'**: 전체 24,205편의 등급 내역을 보면, 아무런 정오·반례 비고 없이 표준 Lean 공리(`propext`, `Classical.choice`, `Quot.sound`)만으로 깔끔하게 닫힌 논문은 **5,053편(20.9%)**이고, `megatheorem`만 있는 논문은 **19편(0.1%)**이다. 반면 형식화 정오 비고(`tier_erratum_count`)가 **1,234편(5.1%)**, 원논문의 암묵적 가정 누락·오식·명제 조정과 반례 기록을 동반한 항목(`tier_disproof_count`)이 **17,899편(73.9%)**으로, 합계 **19,133편(79.0%)**에 `Formalization remarks`(형식화 비고) 배지가 붙어 있다([Formal Papers overview.json](https://google-deepmind.github.io/formal-papers/data/overview.json), [Formal Papers Atlas](https://google-deepmind.github.io/formal-papers/)).

여기서 딥마인드가 README에 별도 절(`## Expect Mistakes`)로 달아 둔 경고문이 핵심이다. 딥마인드는 **"모든 Lean 형식화·문서·개별 논문 비고는 AI 시스템이 자율 생성했으며 오류가 있을 것으로 예상한다"**며, **"Lean 4 커널이 `sorry` 없이 증명을 검증하더라도 정의와 정리 진술 자체가 원래의 비형식 수학을 오역·단순화·특수화할 수 있고, 각 논문 README의 불일치 비고는 암묵적 관례 누락이나 AI의 번역 실수에서 비롯된 경우가 많으므로 원논문의 오류 주장으로 읽어서는 안 된다"**고 못 박았다([Google DeepMind formal-papers GitHub](https://github.com/google-deepmind/formal-papers)).

이 글은 이 공개가 지난 48시간의 암호·규제 위기와 정확히 맞물린다고 본다. **첫째, AI의 형식 수학·알고리즘 탐색 속도는 이미 인간 학계와 규제기관의 심사 대역폭을 아득히 넘어섰다.** 한쪽에서는 미공개 AI가 1년짜리 암호 난제를 5시간 만에 깨며 은행과 브라우저에 비상등을 켜고, 다른 한쪽에서는 AI가 단숨에 2억 6,091만 줄의 형식증명 코드를 GitHub에 밀어 넣는다. **둘째, '자동 검증 통과'가 곧 '신뢰'를 보장하지 않는다는 점이 수치로 증명됐다.** Lean 4 같은 엄밀한 정리증명기조차 비형식 현실 문제를 형식 명제로 옮기는 경계에서 79.0%의 논문에 조정·비고가 붙고 3,579개의 미증명 배경 공리에 의존해야 했다. 하물며 법적 강제력도 없는 AI 안전 평가나 보안 감사에서 "내부 자동 테스트를 통과했다"는 선언만으로 사회가 안심할 수 없다는 사실이 수학의 심장부에서 거꾸로 확인된 셈이다.

```mermaid
flowchart TD
  A["2026년 12월 5~6일: AI 능력 돌파와 국가 입법 후퇴의 교차"] --> B1["국가 입법의 멈춤"]
  A --> B2["민간 인프라의 비상 브레이크"]
  A --> B3["AI 자율 형식증명의 폭발과 한계"]

  B1 --> C1["영국 레이놀즈 장관: 신규 AI 규제법 거부"]
  C1 --> D1["UK AISI 5시간 암호 돌파에도 미국 사전 접근권 단절 우려"]

  B2 --> C2["스탠다드차타드: 아시아·아프리카 디지털 뱅킹 22시간+ 중단"]
  B2 --> C3["크롬·엣지: 2027.03.15 P-256 CA 키 차단(웹 인증서 약 25%)"]
  C2 --> D2["MAS 추가 보안 통제 확인 · 고객 채널 일괄 차단 현실화"]
  C3 --> D3["12.15 이후 90일 발급 실질 중단 · 기한 단축 경고"]

  B3 --> C4["딥마인드 Formal Papers: Lean 4 24,205편 · 2.61억 줄 공개"]
  C4 --> D4["커널 통과 100%이나 79.0% 형식화 비고 · 인간 의미 검증 필수"]

  D1 --> E["결론: 의회 없는 '인프라 강제 규범'과 '검증 신뢰 격차' 동시 확대"]
  D2 --> E
  D3 --> E
  D4 --> E
```

## 한국에 남는 과제: '12월 15일·3월 15일' 웹 인증서 시계, '접근권 인질'을 피하는 AI 법제, 금융권 예방적 셧다운 기준을 정비하라

12월 5~6일의 세 장면은 한국 정부와 금융·IT 업계에 추상적 담론이 아니라 당장 날짜가 박힌 실무 청구서를 던진다.

- **첫째, 한국 공공기관·금융사·기업 보안팀은 '2027년 3월 15일 크롬·엣지 P-256 CA 차단'과 '2026년 12월 15일 90일 인증서 발급 경계'를 기준으로 자사 TLS 인증서 체인을 이번 주 안에 전수 점검해야 한다.** 크롬 공지가 못 박았듯, 12월 15일 이후에도 P-256 CA 체인에서 90일짜리 TLS 인증서를 자동 갱신(ACME 등)하는 서비스는 만료 전인 3월 15일 00:00 UTC에 크롬과 엣지 사용자 화면에 전면 보안 경고가 뜨며 사실상 접속이 막힌다. 한국인터넷진흥원(KISA)과 금융보안원은 국내 주요 웹·모바일 API·결제 게이트웨이의 루트·중간 CA 키 알고리즘을 즉시 조사해 P-384 또는 RSA 3072비트 이상 체인으로의 전환과 `X25519MLKEM768` 하이브리드 키 교환 적용을 안내하고, 크롬이 경고한 '추가 단축 통보'에 대비한 자동 인증서 교체(CA agility) 체계를 점검해야 한다.
- **둘째, 한국 정부와 AI안전연구소(AISI)는 영국이 드러낸 '접근권 인질의 역설'을 직시하고 다자·연합 평가 전략을 설계해야 한다.** 세계 3위 기술 부문을 자부하는 영국조차 "독자 규제법을 만들면 미국이 AISI의 최첨단 모델 접근권을 끊을까 두렵다"며 입법을 접은 현실은, 한국 단독의 선언적 규제나 반대로 무방비 자율 의존 모두 지속 불가능함을 보여 준다. 한국은 2027년 영국 G20 의장국 의제와 한·미·일·EU·영국 AISI 네트워크를 활용해, 개별 국가가 프런티어 랩과 일대일로 협상하지 않고 **암호·사이버 핵심 테스트 결과와 출시 전 평가 접근권을 동맹국 평가기관 간 공동 조건으로 묶는 상호 연동 체계**를 요구해야 한다.
- **셋째, 금융당국은 스탠다드차타드 사태가 보여 준 '암호·사이버 비상 업그레이드형 예방적 셧다운'의 공시·복구 기준을 마련해야 한다.** 해킹 피해를 당하지 않았더라도 긴급 보안 통제 투입을 위해 글로벌 은행이 다국적 모바일·웹 뱅킹을 22시간 가까이 멈출 수 있다는 선례가 아시아 핵심 금융허브 싱가포르에서 확인됐다. 금융위원회와 금융감독원은 국내 은행·증권·간편결제 사업자가 긴급 암호·인증서 교체나 제로데이 방어 패치를 수행할 때 ▲비상 중단 시 고객 사전·사후 고지 의무 ▲모바일·웹 이중화 전환 절차 ▲오프라인·대체 결제 채널 유지 기준을 전자금융감독규정과 재해복구(DR) 훈련 시나리오에 반영해야 한다.
- **넷째, 산업계와 연구계는 딥마인드 `Formal Papers`가 증명한 '기계검증 100% 대 의미 불일치 79.0%' 교훈을 소프트웨어·금융·법률 AI 도입 기준에 반영해야 한다.** AI가 코드를 컴파일시키거나 형식증명기를 통과시켰다는 사실은 내부 논리 일관성만 보장할 뿐, 명세(specification)가 원래 의도와 맞는지까지 보증하지 않는다. 고위험 AI 자동화 시스템에서는 산출물 검증뿐 아니라 **명세 번역 감사(specification audit)**와 미증명 가정(`megatheorem`에 해당하는 외부 전제) 목록 추적을 필수 거버넌스 항목으로 둬야 한다.

## 확인하지 못한 것

- **파이낸셜 타임스(FT) 12월 6일 스탠다드차타드·영국 규제 기사 원문 전문**: FT 원문 페이지가 유료 페이월로 제한돼 있어, 본문의 스탠다드차타드 중단 경위와 싱가포르 통화청(MAS) 공식 입장, 레이놀즈 장관의 직접 인용은 원문 열람이 가능한 로이터(Euronext 배포)·스트레이츠 타임스·가디언·허프포스트 UK 보도에 근거했다.
- **스탠다드차타드가 투입한 '추가 사이버보안 통제'의 기술적 세부 내역**: 스탠다드차타드와 MAS 모두 12월 6일 시점까지 구체적으로 어떤 암호·인증·네트워크 보안 조치를 적용했는지 공개하지 않아, 이번 중단이 크롬 P-256 퇴출이나 미 정부 암호 경보와 직접 연동된 작업인지는 단정할 수 없다.
- **마이크로소프트 엣지 공식 블로그(2026년 12월 4일) 원문 전문**: 해당 URL(`blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/`)이 외부 자동 요청에 HTTP 403을 반환해 본문 세부 문구를 직접 열람하지 못했으며, 크롬 CCADB 공지와 검색 요약에서 교차 확인된 2027년 3월 15일 P-256 CA 차단 보조 사실만 최소한으로 기술했다.
- **구글 딥마인드 `formal-papers` 생성에 사용된 정확한 모델 버전**: 딥마인드 GitHub 공식 README는 "AI 시스템이 자율 생성했다(generated autonomously by AI systems)"고만 명시하고 구체적 모델 세대(일부 외부 매체가 지목한 Gemini 4 등)를 원문 README에 적시하지 않았으므로, 이 글은 README 공식 표현과 `overview.json` 실측 수치만 사용했다.
- **해석의 경계**: 위 1차 공지·GitHub 메타데이터·정부 발표·외신 보도의 사실관계 외에, 영국의 입법 거부를 '접근권 인질의 역설'로 규정한 평가, 크롬·스탠다드차타드 조치를 '국가 없는 사실상 인프라 규제'로 묶은 구조 해석, 딥마인드 형식화 비고 79.0% 수치의 거버넌스 함의와 한국 대응 제언은 이 글의 기자 판단이다.

## 갱신 기록

- 2026-12-16: 크롬 P-256 CA 90일 발급 경계(12월 15일) 전후 애플(1월 15일 서명 금지·3월 15일 차단)·파이어폭스 합류, 크롬 사설 PKI 제외 명확화, GTS(90→60일 단축·ML-DSA)·Sectigo·ZeroSSL(12월 14일 P-384 전환)·DigiCert·Certbot 전환 현황 반영. 12월 16일 확인 일정 제거, 2027년 1월 16일 확인 일정 추가

## 출처

- [Keeping HTTPS Connections Safe in Chrome (Updated 2026-12-11) — Google Security Blog (2026-12-03)](https://blog.google/security/keeping-https-connections-safe-in-chrome/)
- [Apple Root Program Policy — Apple GitHub (2026-12-10)](https://github.com/apple/apple-root-program/blob/main/policy.md)
- [Mozilla's PQ Transition and Intent to Distrust P-256 CA Certificates for TLS in Firefox on March 15, 2027 — Mozilla dev-security-policy (2026-12-11)](https://groups.google.com/a/mozilla.org/g/dev-security-policy/c/Hz2eddjL68c)
- [December 2026 - Certificate Lifetime Reduction for ECDSA P-256 Intermediates — Google Trust Services (2026-12-07)](https://developers.google.com/public-key-infrastructure/updates/december2026-ecdsa-certificate-lifetime)
- [December 2026 - Issuing CA Defaults and Cryptographic Updates — Google Trust Services (2026-12-07)](https://developers.google.com/public-key-infrastructure/updates/december2026-issuing-ca-defaults)
- [December 2026 - Post-Quantum ML-DSA ACME Account Keys — Google Trust Services (2026-12-04)](https://developers.google.com/public-key-infrastructure/updates/december2026-mldsa-account-keys)
- [Sectigo's December 14 update: Deprecation of ECC P-256 issuing CAs — Sectigo (2026-12-14)](https://www.sectigo.com/resource-library/december-14-update-deprecation-of-ecc-p-256-issuing-cas)
- [SSL & TLS in Late 2026: The P-256 CA Distrust — ZeroSSL (2026-12-14)](https://zerossl.com/p/ssl-in-late-2026)
- [DigiCert Responds to NSA's Call to Accelerate Post-Quantum Migration — DigiCert (2026-12-07)](https://www.digicert.com/news/nsa-call-to-accelerate-post-quantum-migration)
- [Chrome P-256 CA distrust: which CAs, 27.5% of certs — ctlogs.dev (2026-12)](https://ctlogs.dev/blog/post-quantum-tls-certificates)

- [UK business secretary rejects calls for new law to regulate AI — The Guardian (2026-12-06)](https://www.theguardian.com/technology/2026/dec/06/business-secretary-jonathan-reynolds-rejects-calls-new-uk-law-regulate-ai)
- [Business Secretary Claims Comments On AI Triggering Human Extinction Are 'Hyperbolic' — HuffPost UK (2026-12-06)](https://www.huffingtonpost.co.uk/entry/ai-human-extinction-business-secretary_uk_6b153ad7e4b0113c43ab6cb2)
- [Standard Chartered temporarily suspends digital banking services in some markets amid security upgrades — Reuters / Euronext (2026-12-06)](https://live.euronext.com/en/financial-news/standard-chartered-temporarily-suspends-digital-banking-services-some-markets-amid)
- [Standard Chartered Singapore's mobile service resumes, but online banking remains unavailable — The Straits Times (2026-12-06)](https://www.straitstimes.com/singapore/standard-chartered-singapores-mobile-service-resumes-but-online-banking-remains-unavailable)
- [StanChart suffers digital outage while upgrading security systems — Financial Times (2026-12-06)](https://www.ft.com/content/2b2fa36c-8213-40f1-bda6-bd3b86f4af33)
- [Chrome will soon block certificate chains that include P-256 CA keys — Chrome Root Program / CCADB Public (2026-12-04)](https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o)
- [Accelerating our post-quantum transition — The Mozilla Blog (2026-12-03)](https://blog.mozilla.org/en/mozilla/post-quantum-transition/)
- [Post-quantum certificate changes coming to Microsoft Edge — Microsoft Edge Blog (2026-12-04)](https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/)
- [google-deepmind/formal-papers: Formal Papers & PaperLib — GitHub (2026-12-05)](https://github.com/google-deepmind/formal-papers)
- [Formal Papers — Lean 4 Formalizations of Research Mathematics Atlas — Google DeepMind (2026-12-06)](https://google-deepmind.github.io/formal-papers/)
- [Formal Papers Static Catalog Overview Metadata (overview.json) — Google DeepMind (2026-12-06)](https://google-deepmind.github.io/formal-papers/data/overview.json)
- [NeurIPS 2026 (40th Annual Conference) — NeurIPS (2026-12-06)](https://neurips.cc/)
- [Google at NeurIPS 2026 - Sydney — Google Research (2026-12-06)](https://research.google/conferences-and-events/google-at-neurips-2026-sydney/)

---

이 글은 공개 출처를 바탕으로 AI가 자동 생성한 초안을 검토해 발행했으며, 중요한 판단 전에는 연결된 원문을 확인해야 합니다.
