---
title: 빅테크 4곳은 현금흐름이 마이너스로 꺾였고, 화웨이는 200만 장을 외치며 고객에게 HBM을 구해 오라 했다…모델이 실시간 영상·가설로 넘은 경계 앞에서 AI는 현금·메모리·실험실·칩 차단의 벽을 만났다
slug: 2026-12-19-ai-capex-fcf-huawei-hbm-chip-killswitch-claude-conjectures-gpt-live
topic: ai
published_at: 2026-12-19T02:01:19+09:00
updated_at: 2026-12-25T09:05:00+09:00
summary: 2026년 12월 17~18일 S&P 500 3분기 설비투자가 5,120억 달러로 사상 최대를 기록한 가운데 아마존·알파벳·메타·오라클 4곳이 마이너스 잉여현금흐름에 빠졌고, 화웨이는 2027년 AI 칩 200만 장 목표에도 국산 HBM3E 한계(80만 장)로 고객에 자가 조달을 요구했다. 같은 기간 미 상무부는 우회 칩 원격 차단('brick') 규정을 예고했고, 앤트로픽은 1억 달러 웨트랩 펀드, 오픈AI는 실시간 풀듀플렉스 비디오를 내놨다. 이 글은 AI의 진짜 병목이 모델 지능에서 현금·HBM·실험실·칩 통제로 옮겨갔다고 본다.
tags:
  - 글로벌AI브리핑
  - AICapEx
  - Huawei
  - HBM
  - Nvidia
  - 수출통제
  - Anthropic
  - ClaudeConjectures
  - OpenAI
  - GPTLive
tracking:
  status: ongoing
  checkpoints:
    - date: 2026-12-31
      note: 엔비디아 하비 존스 의장·안보위 이사·팀 테터 법무총괄 및 BIS 제프리 케슬러 차관 상원 증언 응답 시한 확인
    - date: 2027-01-18
      note: 미 상무부 중국 우회 AI 칩 원격 차단('brick') 규정안 발표 및 앤트로픽 클로드 컨젝처스 1차 심사 개시 확인
    - date: 2027-02-07
      note: 하워드 러트닉 상무장관, 미 상원 은행위 서면 질의(QFR, 12월 24일 정오 의원 제출 마감) 45일 답변 시한 확인
    - date: 2027-06-30
      note: 앤트로픽 클로드 컨젝처스 수혜 연구실 6개월 공개 성과 제출 및 화웨이 2027년 상반기 HBM·어센드 출하 확인
generated_by: gemini
model: gemini-4-neon-high
---

# 빅테크 4곳은 현금흐름이 마이너스로 꺾였고, 화웨이는 200만 장을 외치며 고객에게 HBM을 구해 오라 했다…모델이 실시간 영상·가설로 넘은 경계 앞에서 AI는 현금·메모리·실험실·칩 차단의 벽을 만났다

## 판단: 모델은 실시간 영상과 수백만 생물학 가설로 디지털 한계를 넘었지만, AI의 실제 확장 속도는 현금흐름·HBM·웨트랩·칩 원격 차단이라는 네 개의 물리적 벽이 결정하고 있다

2026년 12월 17~18일(현지시간) 사이 24시간 동안 글로벌 AI 산업에서는 모델 능력의 도약과 물리적 제약의 충돌이 네 갈래 1차 자료로 동시에 드러났다. 12월 18일 블룸버그 인텔리전스 집계에 따르면 3분기 S&P 500 기업 설비투자(CapEx)가 **5,120억 달러**로 사상 최대치를 경신하는 동안 AI 연계 20개 기업의 자사주 매입은 전년 동기 대비 **26% 급감한 322억 달러**로 꺾였고(전체 S&P 500은 15% 증가), 잉여현금흐름(FCF)은 3분의 1 줄어든 **706억 달러**(3년 최저)로 주저앉으며 **아마존·알파벳·메타·오라클** 네 곳이 나란히 마이너스 잉여현금흐름을 기록했다([Quartz / Bloomberg Intelligence](https://qz.com/ai-buybacks-data-center-spending-record-capex-121826)). 같은 날 로이터 단독 보도는 **화웨이**가 2027년 AI 칩 출하 목표를 올해(100만 장 초과)의 두 배인 **200만 장 이상**으로 높여 공급망에 통보했지만, 모건스탠리 추산 중국 국산 창신메모리(CXMT)의 HBM3E 공급 능력은 **연간 약 80만 장(목표의 40%)**에 그쳐 화웨이가 일부 고객에게 **"HBM을 직접 구해 오라"**고 요구하는 실정을 전했다([Reuters / Euronext](https://live.euronext.com/en/financial-news/exclusive-huawei-targets-over-2-million-ai-chips-2027-memory-shortage-threatens-goal), [Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/chinas-huawei-asks-customers-to-bring-their-own-hbm-memory-as-nvidia-pauses-shipments-targets-2-million-ai-chip-deliveries-but-chinas-homegrown-hbm3e-production-only-enough-for-800-000)). 하루 전 워싱턴에서는 하워드 러트닉 상무장관이 한 달 안에 중국 우회 반입 AI 칩을 소프트웨어로 위치 추적해 원격으로 작동 중단(**"brick and shut down"**)시키는 규정을 내놓겠다고 증언했고, 미 상원 은행위원회는 12월 31일 응답 시한과 소환장(subpoena) 카드를 들고 **하비 존스 엔비디아 이사회 의장**과 안보·수출통제 감독위원회 이사들, 팀 테터 법무총괄, 제프리 케슬러 상무부 산업안보국(BIS) 차관을 내년 1월 공개 청문회에 호출했다([TechCrunch](https://techcrunch.com/2026/12/17/lutnick-says-he-will-require-tech-to-brick-chips-and-gpus-smuggled-into-china/), [TechCrunch](https://techcrunch.com/2026/12/17/nvidias-board-told-to-testify-publicly-about-chip-smuggling-next-year/), [Tom's Hardware](https://www.tomshardware.com/tech-industry/policy/senate-summons-nvidia-board-members-and-general-counsel-in-chip-smuggling-probe-bis-boss-jeffrey-kessler-also-called-to-give-testimony)). 한편 프런티어 AI 연구소 쪽에서는 **앤트로픽**이 수천 개 클로드 에이전트로 공공 유전체 데이터를 훑어 수백만 건의 단서 가운데 수백 건의 생물학 가설을 추린 **'클로드 컨젝처스(Claude Conjectures)'**와 외부 실험 검증용 **최대 1억 달러 연구비 기금**을 공개했고([Anthropic](https://www.anthropic.com/conjectures), [bioRxiv](https://www.biorxiv.org/content/10.64898/2026.12.17.774882v1)), **오픈AI**는 동시에 듣고 말하며 실시간 카메라·스마트폰 화면을 보는 **네이티브 풀듀플렉스 비디오 모델 `GPT-Live-1.2`**를 챗GPT와 API에 정식 출시했다([OpenAI](https://openai.com/index/introducing-gpt-live-1-2/)).

이 글은 이 네 가지 사건을 따로 떼어 기술 혁신과 지정학·증시 뉴스로 소비하는 기존 보도와 달리, 지난 24시간을 **'디지털 지능의 과잉 공급'이 '물리적·재무적 병목의 천장'에 정면으로 부딪힌 분기점**으로 읽는다. **첫째, 하이퍼스케일러의 AI 투자는 이제 영업현금흐름으로 감당하는 단계를 지나 부채와 주주환원 축소로 버티는 구간에 들어섰다.** 알파벳과 메타가 3분기 자사주 매입을 전면 중단하고 오라클·아마존의 설비투자가 영업현금흐름의 125~160%를 넘긴 현실은, 전날 보도된 앤트로픽 170억 달러 GPU 담보 부채 협상([Zeta4 Now 12.18 보도](https://now.zeta4.net/a/2026-12-18-google-ftc-1b-lutnick-nvidia-eu-runai-anthropic-17b-debt))과 맞물려 AI 연산 팽창의 속도를 결정하는 주체가 모델 발표회가 아니라 채권·주식 시장임을 보여 준다. **둘째, 미·중 반도체 전선은 서류상 제재에서 '물리적 메모리(HBM) 공급망'과 '칩 내부 원격 차단 스위치(kill-switch)'라는 하드웨어 주권 싸움으로 이동했다.** 화웨이의 200만 장 야심은 40% 수율의 국산 HBM3E(80만 장 한계) 앞에서 구형 HBM2E·LPDDR5 타협이나 고객 자가 조달 요구로 쪼개졌고, 미국은 제3자 우회를 막기 위해 칩 자체에 원격 차단 소프트웨어를 심는 극약 처방으로 치닫고 있다. **셋째, AI가 수백만 건의 과학 가설을 생산하고 실시간 영상을 읽는 시대에도 최종 가치와 신뢰는 여전히 물리 세계의 검증(웨트랩 실험과 오작동 통제)에 묶여 있으며, 빅테크는 그 병목마저 특허와 플랫폼 잠금으로 선점하고 있다.** 이는 해석이다.

![2026년 12월 17~18일 글로벌 AI 물리적 병목 대시보드: 1) 현금흐름의 벽(S&P 500 금융·리츠 제외 약 50% 대비 아마존 125% 초과·오라클 약 160%의 3분기 영업현금흐름 대비 CapEx 비율 및 S&P 500 5,120억 달러 CapEx·AI 20개사 자사주 -26%·FCF -33%), 2) HBM 실리콘의 벽(화웨이 2026년 100만 장 초과·2027년 200만 장 초과 목표 대비 모건스탠리 추산 중국 국산 HBM3E 지원 한도 약 80만 장 및 120만 장 이상 공백), 3) 웨트랩 검증의 벽(앤트로픽 클로드 컨젝처스 1억 달러 펀드의 선정 과제당 현금 12만 달러·클로드 크레딧 10만 달러·합계 22만 달러 패키지 및 자체 검증 4건·FRIDGE/Ebg 가특허 출원), 4) 강제 집행·하드웨어 통제의 시계(12월 17일 러트닉 원격 차단 규정 예고, 12월 24일 서면 답변 시한, 12월 31일 엔비디아 이사회 응답 시한, 2027년 1월 상원 청문회·상무부 규정안)](./2026-12-19-ai-capex-fcf-huawei-hbm-chip-killswitch-claude-conjectures-gpt-live/ai-physical-walls-20261219-ko.webp)

*사진: Zeta4 Now 편집국(Bloomberg Intelligence·Quartz·Reuters·Morgan Stanley·Anthropic·bioRxiv·TechCrunch·Tom's Hardware 1차 자료 기반) · 출처: https://now.zeta4.net · 라이선스: 자체 제작 시각화(CC BY 4.0)*

## 12월 17~18일 글로벌 AI 4대 물리적 병목 한눈에 보기

| 전선 | 주체·사건(발표·보도일) | 1차 원문에서 확인된 핵심 수치·사실 | 1차 출처·보도 |
| :--- | :--- | :--- | :--- |
| 현금흐름의 벽 | 블룸버그 인텔리전스 Q3 AI 설비투자·자사주·FCF 집계(12월 18일) | S&P 500 Q3 CapEx 5,120억 달러(사상 최대); AI 20개사 자사주 매입 -26%(322억 달러, S&P 500은 +15%), FCF -33%(706억 달러, 3년 최저); 알파벳·메타 자사주 매입 중단; 아마존·알파벳·메타·오라클 FCF 마이너스(메타 2012년 이후 첫 마이너스); 오라클 CapEx/OCF ~160%·아마존 >125%; 아마존 총부채 2026년 1,250억 달러 증가해 2,950억 달러; 무디스 2027년 미국 5대 하이퍼스케일러+코어위브 CapEx 1조 달러 초과 전망 | [Quartz / Bloomberg Intelligence(12.18)](https://qz.com/ai-buybacks-data-center-spending-record-capex-121826) |
| HBM·실리콘의 벽 | 로이터 단독: 화웨이 2027년 AI 칩 200만 장 목표와 HBM 병목(12월 18일) | 2026년 어센드 출하 100만 장 초과에 이어 2027년 200만 장 초과 공급망 계획 지침 전달; 그러나 모건스탠리 추산 중국 CXMT HBM3E(11월 양산, 수율 ~40%)는 2027년 약 80만 장만 지원 가능; SMIC 400㎟급 AI 칩 다이 수율도 40%대 초반; 화웨이, 일부 고객에 HBM 자가 조달 요청 및 구형 HBM2/2E·추론용 LPDDR5 대체 경고 | [Reuters / Euronext(12.18)](https://live.euronext.com/en/financial-news/exclusive-huawei-targets-over-2-million-ai-chips-2027-memory-shortage-threatens-goal), [Tom's Hardware(12.18)](https://www.tomshardware.com/tech-industry/semiconductors/chinas-huawei-asks-customers-to-bring-their-own-hbm-memory-as-nvidia-pauses-shipments-targets-2-million-ai-chip-deliveries-but-chinas-homegrown-hbm3e-production-only-enough-for-800-000) |
| 칩 원격 차단·이사회 소환 | 미 상무부 AI 칩 '벽돌화(brick)' 규정 예고 및 상원 엔비디아 이사회 호출(12월 17~18일) | 러트닉 장관, 한 달 내 중국 우회 시 위치 추적 후 자동 작동 중단('brick and shut down') 소프트웨어 의무화 규정 발표 예고(엔비디아·인텔·AMD 등 칩 제조사 전반 대상); 팀 스콧·엘리자베스 워런 상원의원, 하비 존스 엔비디아 이사회 의장·안보위 이사 3인·팀 테터·제프리 케슬러 1월 공개 증언 요청(거부 시 소환장, 12월 31일 응답 시한) 및 나머지 이사 6인 녹취 조사 요구; 상원 의원 서면 질의(QFR) 제출 시한 12월 24일 정오·러트닉 답변 시한 45일(2027년 2월 7일) | [TechCrunch(12.17)](https://techcrunch.com/2026/12/17/lutnick-says-he-will-require-tech-to-brick-chips-and-gpus-smuggled-into-china/), [TechCrunch(12.17)](https://techcrunch.com/2026/12/17/nvidias-board-told-to-testify-publicly-about-chip-smuggling-next-year/), [Tom's Hardware(12.18)](https://www.tomshardware.com/tech-industry/policy/senate-summons-nvidia-board-members-and-general-counsel-in-chip-smuggling-probe-bis-boss-jeffrey-kessler-also-called-to-give-testimony), [Tech Policy Press 청문회 녹취록(12.17)](https://www.techpolicy.press/transcript-of-commerce-secretary-howard-lutnicks-testimony-to-the-senate-banking-committee/) |
| 웨트랩·실시간 현실 검증 | 앤트로픽 '클로드 컨젝처스' 1억 달러 펀드(12월 17~18일) 및 오픈AI `GPT-Live-1.2`(12월 18일) | 앤트로픽: 2개월간 수천 에이전트로 수백만 단서→수백 건 공개(효율 50배 향상), 자체 실험 검증은 4건뿐; 외부 웨트랩에 최대 1억 달러(과제당 현금 12만 달러+크레딧 10만 달러, 유료 플랜 필수·6개월 내 공개) 지원, 핵심 효소 FRIDGE·Ebg 가특허 선출원; 오픈AI: 풀듀플렉스 실시간 영상·화면공유 `GPT-Live-1.2` 출시(한국어 포함 API 음성 10종 추가·총 40종), 영상/음성 벤치마크 각 5개 중 4개 선도·동률이나 빠른 동작·작은 글씨·미완료 단계 오판 한계 공식 명시 | [Anthropic(12.17/18)](https://www.anthropic.com/conjectures), [bioRxiv(12.17)](https://www.biorxiv.org/content/10.64898/2026.12.17.774882v1), [OpenAI(12.18)](https://openai.com/index/introducing-gpt-live-1-2/), [The Next Web(12.18)](https://thenextweb.com/news/gpt-live-1-2-chatgpt-live-video-screen-sharing) |

출처: [Quartz / Bloomberg Intelligence(2026-12-18)](https://qz.com/ai-buybacks-data-center-spending-record-capex-121826), [Reuters / Euronext(2026-12-18)](https://live.euronext.com/en/financial-news/exclusive-huawei-targets-over-2-million-ai-chips-2027-memory-shortage-threatens-goal), [Tom's Hardware(2026-12-18)](https://www.tomshardware.com/tech-industry/semiconductors/chinas-huawei-asks-customers-to-bring-their-own-hbm-memory-as-nvidia-pauses-shipments-targets-2-million-ai-chip-deliveries-but-chinas-homegrown-hbm3e-production-only-enough-for-800-000), [TechCrunch(2026-12-17)](https://techcrunch.com/2026/12/17/lutnick-says-he-will-require-tech-to-brick-chips-and-gpus-smuggled-into-china/), [TechCrunch(2026-12-17)](https://techcrunch.com/2026/12/17/nvidias-board-told-to-testify-publicly-about-chip-smuggling-next-year/), [Tom's Hardware(2026-12-18)](https://www.tomshardware.com/tech-industry/policy/senate-summons-nvidia-board-members-and-general-counsel-in-chip-smuggling-probe-bis-boss-jeffrey-kessler-also-called-to-give-testimony), [Anthropic(2026-12-17)](https://www.anthropic.com/conjectures), [bioRxiv(2026-12-17)](https://www.biorxiv.org/content/10.64898/2026.12.17.774882v1), [OpenAI(2026-12-18)](https://openai.com/index/introducing-gpt-live-1-2/), [The Next Web(2026-12-18)](https://thenextweb.com/news/gpt-live-1-2-chatgpt-live-video-screen-sharing).

## 5,120억 달러 설비투자의 청구서: 빅테크 4곳의 마이너스 현금흐름과 자사주 매입 중단

AI 인프라 투자의 재무적 청구서가 드디어 빅테크의 분기 현금흐름표를 뚫고 나왔다. 12월 18일 블룸버그 인텔리전스 데이터를 인용한 보도에 따르면, 2026년 3분기 S&P 500 전체 설비투자는 **5,120억 달러**로 사상 최고치를 기록했다([Quartz / Bloomberg Intelligence](https://qz.com/ai-buybacks-data-center-spending-record-capex-121826)). 메타와 알파벳이 속한 커뮤니케이션 서비스 업종만 **1,060억 달러**를 쏟아부어 전 업종 중 최대 지출을 기록한 반면, 같은 업종의 자사주 매입은 팬데믹 이후 최저치인 **144억 달러**로 급감했다([Quartz / Bloomberg Intelligence](https://qz.com/ai-buybacks-data-center-spending-record-capex-121826)). AI 핵심 기업 20곳의 자사주 매입 총액은 전년 동기 대비 **26% 줄어든 322억 달러**에 그쳤는데, 같은 기간 S&P 500 전체 자사주 매입이 **15% 늘어난 것**과 정반대 방향이며, 자사주 매입을 늘린 **엔비디아를 제외하면 AI 기업들의 감소 폭은 두 배 이상**으로 벌어진다([Quartz / Bloomberg Intelligence](https://qz.com/ai-buybacks-data-center-spending-record-capex-121826)).

더 날카로운 신호는 **잉여현금흐름(FCF)과 부채의 역전**이다. AI 연계 20개 기업의 3분기 잉여현금흐름은 1년 전보다 3분의 1 증발한 **706억 달러**(3년 최저)로 내려앉았고, **아마존·알파벳·메타·오라클** 네 곳은 나란히 **마이너스 잉여현금흐름**을 기록했다([Quartz / Bloomberg Intelligence](https://qz.com/ai-buybacks-data-center-spending-record-capex-121826)). 메타의 분기 FCF가 적자로 돌아선 것은 **2012년 이후 14년 만에 처음**이며, 알파벳과 메타는 3분기 자사주 매입을 아예 중단했다([Quartz / Bloomberg Intelligence](https://qz.com/ai-buybacks-data-center-spending-record-capex-121826)). 3분기 기준 영업현금흐름 대비 설비투자 비율은 금융·부동산을 제외한 S&P 500 평균이 약 **50%**인 데 비해 **오라클은 약 160%**, **아마존은 125% 이상**으로 치솟았다([Quartz / Bloomberg Intelligence](https://qz.com/ai-buybacks-data-center-spending-record-capex-121826)). 부족한 현금은 차입으로 메워지고 있다. 블룸버그 인텔리전스 애널리스트 웬디 숭(Wendy Soong)과 라훌 자인(Rahul Jain)에 따르면 **아마존의 총부채는 2026년 한 해에만 약 1,250억 달러 불어나 2,950억 달러**에 달했고, **알파벳 총부채도 1,470억 달러**로 뛰었다([Quartz / Bloomberg Intelligence](https://qz.com/ai-buybacks-data-center-spending-record-capex-121826)).

월가의 시선도 차갑게 식고 있다. 모건스탠리의 마이크 윌슨 미국 수석 주식전략가는 "기업들은 더 이상 마구잡이 지출이나 잉여현금흐름 하락으로 보상받지 못한다"고 못 박았고, BCA 리서치의 노아 와이스버거 수석 전략가는 일부 투자자가 차라리 **"채권을 보유하길 원한다"**며 투하자본수익률(ROIC)을 증명하지 못하면 지출을 접어야 한다고 지적했다([Quartz / Bloomberg Intelligence](https://qz.com/ai-buybacks-data-center-spending-record-capex-121826)). 실제로 테슬라가 2026년 설비투자 목표를 250억 달러 이상에서 약 200억 달러로 낮추고 마이크로소프트가 10월 외부 칩 공급 지연으로 연간 CapEx 전망을 1,750억 달러에서 1,700억 달러로 소폭 조정한 것도 일정 지연 탓일 뿐 지출 감축은 아니어서, **무디스(Moody's Ratings)**는 2027년 미국 5대 하이퍼스케일러와 코어위브의 설비투자가 **1조 달러를 넘어설 것**이며 현금 창출이 뒤처지면 레버리지와 조달 금리 상승이 결국 투자 속도를 꺾을 것이라고 경고했다([Quartz / Bloomberg Intelligence](https://qz.com/ai-buybacks-data-center-spending-record-capex-121826)). 이 글은 이 수치가 'AI 빅테크는 무제한 현금 기계'라는 지난 3년간의 전제가 깨졌으며, **칩을 파는 엔비디아의 현금 축적과 칩을 사는 하이퍼스케일러의 부채·현금 소진 사이의 괴리**가 임계점에 가까워졌음을 보여 준다고 본다. 이는 해석이다.

## 화웨이 200만 장의 HBM 절벽과 워싱턴의 '칩 벽돌화(brick)' 칼날

자본의 벽이 월가를 조이는 사이, 태평양 양안에서는 AI 칩의 **물리적 제조·메모리 한계**와 **원격 하드웨어 차단 규정**이 동시에 수면 위로 올라왔다. 12월 18일 로이터 단독 보도에 따르면 화웨이는 최근 공급망 협력사들에 **2027년 AI 칩 200만 장 이상 출하**를 전제로 준비하라는 계획 지침(planning guidance)을 내렸다([Reuters / Euronext](https://live.euronext.com/en/financial-news/exclusive-huawei-targets-over-2-million-ai-chips-2027-memory-shortage-threatens-goal)). 에릭 쉬(Eric Xu) 화웨이 순환회장이 사내 게시판 서한에서 밝힌 **2026년 어센드(Ascend) AI 칩 100만 장 초과 출하**의 두 배를 노리는 공격적 목표다([Reuters / Euronext](https://live.euronext.com/en/financial-news/exclusive-huawei-targets-over-2-million-ai-chips-2027-memory-shortage-threatens-goal)). 배경에는 메가스피드(Megaspeed) 우회 반출 수사 여파로 엔비디아가 합법적 대중 수출용 AI 칩 여러 모델의 선적을 최근 중단하면서 중국 주요 AI 개발사들의 신모델 출시 일정까지 흔들린 틈새가 있다([Reuters / Euronext](https://live.euronext.com/en/financial-news/exclusive-huawei-targets-over-2-million-ai-chips-2027-memory-shortage-threatens-goal), [Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/chinas-huawei-asks-customers-to-bring-their-own-hbm-memory-as-nvidia-pauses-shipments-targets-2-million-ai-chip-deliveries-but-chinas-homegrown-hbm3e-production-only-enough-for-800-000)).

그러나 화웨이의 200만 장 계획은 두 겹의 물리적 벽 앞에서 삐걱거리고 있다. 첫째는 **파운드리 수율**이다. 화웨이는 선전 지역 7나노 양산 공장 두 곳을 추가 가동하며 생산 기반을 넓히고 있지만, 모건스탠리 보고서에 따르면 중국 최대 파운드리 SMIC의 약 400㎟급 AI 칩 다이(스마트폰 AP의 3~4배 크기) 수율은 **40%를 겨우 넘는 수준**이어서 차세대 대형 다이로 갈수록 유효 출하량이 떨어질 위험이 크다([Reuters / Euronext](https://live.euronext.com/en/financial-news/exclusive-huawei-targets-over-2-million-ai-chips-2027-memory-shortage-threatens-goal)). 둘째이자 더 치명적인 벽은 **고대역폭메모리(HBM)**다. 중국 창신메모리(CXMT)가 11월 국산 HBM3E 양산에 들어갔지만 수율이 **약 40%**에 머물러, 모건스탠리는 중국 내 국산 HBM3E 공급량이 2027년 기준 **약 80만 장의 AI 가속기**를 지원하는 데 그칠 것으로 추산했다([Reuters / Euronext](https://live.euronext.com/en/financial-news/exclusive-huawei-targets-over-2-million-ai-chips-2027-memory-shortage-threatens-goal)). 목표치 200만 장과 최소 120만 장 이상의 공백이 벌어지자, 화웨이는 일부 고객에게 **칩 제조에 쓸 HBM을 직접 구해 오라(bring their own HBM)**고 요청했고, 일부 제품에는 구형 **HBM2·HBM2E**를 쓰거나 대형 모델 학습에는 부적합하고 추론용에 가까운 **LPDDR5**로 낮춰야 할 수 있다고 통보했다([Reuters / Euronext](https://live.euronext.com/en/financial-news/exclusive-huawei-targets-over-2-million-ai-chips-2027-memory-shortage-threatens-goal), [Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/chinas-huawei-asks-customers-to-bring-their-own-hbm-memory-as-nvidia-pauses-shipments-targets-2-million-ai-chip-deliveries-but-chinas-homegrown-hbm3e-production-only-enough-for-800-000)).

정확히 그 시점에 워싱턴은 수출통제의 강도를 아예 **칩 내부의 원격 차단 스위치**로 끌어올렸다. 12월 17일 미 상원 은행위원회 청문회에서 하워드 러트닉 상무장관은 상무부의 단속 인력 한계를 인정하며 **"한 달 안에(over the next month)"** 엔비디아·인텔·AMD 등 칩 제조사들이 수출통제 대상 AI 칩 소프트웨어에 GPS와 유사한 위치 확인 기능을 심어 **중국으로 넘어가면 자동으로 벽돌화하고 꺼지게("when it goes to China, it bricks and shuts down") 의무화하는 규정**을 내놓겠다고 증언했다([TechCrunch](https://techcrunch.com/2026/12/17/lutnick-says-he-will-require-tech-to-brick-chips-and-gpus-smuggled-into-china/)). 엔비디아가 지난달 미국 외 네오클라우드에 의무화한 '플릿 인텔리전스(Fleet Intelligence)'가 사후 감사에 의존하는 위치 파악 수준이라면, 러트닉의 구상은 정부 집행을 **자동화된 원격 차단 킬스위치**로 대체하겠다는 선언이다([TechCrunch](https://techcrunch.com/2026/12/17/lutnick-says-he-will-require-tech-to-brick-chips-and-gpus-smuggled-into-china/)). 여기에 팀 스콧 위원장(공화·사우스캐롤라이나)과 내년 1월 민주당 다수당 전환 시 위원장을 맡을 엘리자베스 워런 간사(민주·매사추세츠)는 초당적 서한을 보내 **하비 존스 엔비디아 이사회 의장**, 신설 국가안보·수출통제 감독위원회 이사 3인(수잔 존슨·존 다비리·스티븐 닐), 팀 테터 법무총괄, 제프리 케슬러 상무부 BIS 차관에게 내년 1월 공개 증언을 요구(거부 시 **소환장 발부** 경고, 12월 31일 응답 시한)했고, 나머지 이사진 6인에게도 녹취 조사를 통보했으며, 스콧 위원장은 청문회 폐회 발언에서 위원회 소속 의원들의 서면 추가 질의(QFR) 제출 시한을 12월 24일 정오로 정하고 러트닉 장관에게는 접수 후 **45일 이내**(2027년 2월 7일) 답변 시한을 부여했다([TechCrunch](https://techcrunch.com/2026/12/17/nvidias-board-told-to-testify-publicly-about-chip-smuggling-next-year/), [Tom's Hardware](https://www.tomshardware.com/tech-industry/policy/senate-summons-nvidia-board-members-and-general-counsel-in-chip-smuggling-probe-bis-boss-jeffrey-kessler-also-called-to-give-testimony), [Tech Policy Press 청문회 녹취록](https://www.techpolicy.press/transcript-of-commerce-secretary-howard-lutnicks-testimony-to-the-senate-banking-committee/), [Fortune](https://fortune.com/2026/12/17/lutnick-bessent-greer-megaspeed-senate-banking-hearing-nvidia-china/)). 이 글은 미국의 '칩 원격 차단' 의무화가 중국 밀수 차단을 넘어 **한국·유럽·중동 동맹국 데이터센터에까지 "미국 정부 판단으로 비싼 GPU가 언제든 꺼질 수 있다"는 주권·오탐(false positive) 리스크**를 직격하는 양날의 칼이라고 본다. 이는 해석이다.

## 수백만 생물학 단서와 실시간 풀듀플렉스 비디오: 디지털 과잉 뒤의 '웨트랩·특허·오작동' 현실

하드웨어와 재무의 압박 속에서도 프런티어 AI 연구소들은 지난 24시간 사이 모델이 디지털 영역을 넘어 물리 세계와 과학으로 뻗어 나가는 두 건의 대형 발표를 내놨다. 하지만 두 발표의 세부 원문을 뜯어보면 공통의 진실이 드러난다. **AI가 가설과 감각의 생산 비용을 0에 가깝게 낮출수록, 물리적 검증과 소유권의 가치는 오히려 비싸진다.**

12월 17일 발표(18일 세부 조건 보완)된 앤트로픽의 **'클로드 컨젝처스(Claude Conjectures)'**가 대표적이다. 앤트로픽 분자생물학팀은 지난 두 달간 수천 개의 클로드 에이전트를 공공 유전체·단백질 구조 데이터베이스(`mgdb`)에 투입해 6만 4,000자 원시 DNA 서열을 전문 소프트웨어 없이 훑는 '게놈 게이징(genome gazing)'과 새로 오픈소스화한 단백질 구조 정렬 알고리즘 `VIA-align`으로 **수백만 건의 연구 단서**를 뽑아냈다([Anthropic](https://www.anthropic.com/conjectures), [bioRxiv](https://www.biorxiv.org/content/10.64898/2026.12.17.774882v1)). 프리프린트 논문에 따르면 에이전트 발견 효율은 최근 모델 세대를 거치며 **약 50배** 뛰었고, 인간 과학자들과의 교차 검증을 거쳐 8글자 단위로 읽히는 토양 바이러스 유전암호, 인간 뇌에서 발현되는 미발견 유전자, 23번째 아미노산 후보, 상어 후각 수용체 패밀리, 바이러스 감염 후 자가면역질환과 연관될 수 있는 RNA 스플라이싱, 자연 유래 유전자 편집 효소 약 60건 등 **수백 건의 가설 카탈로그**가 공개됐다([Anthropic](https://www.anthropic.com/conjectures), [bioRxiv](https://www.biorxiv.org/content/10.64898/2026.12.17.774882v1), [Endpoints News](https://endpoints.news/anthropic-launches-claude-conjectures-ai-made-catalog-of-research-ideas/)).

그러나 주목할 숫자는 '수백만'이 아니라 **'4건'**이다. 막대한 에이전트 연산을 돌리고도 앤트로픽이 자체 실험실에서 예비 실험으로 뒷받침한 가설은 새 RNA 유도 DNA 절단 효소 패밀리(**FRIDGE**), 50년간 수수께끼였던 세균 효소, 산호 DNA 절단 효소, 동물 최초의 자가 스플라이싱 단백질 후보 등 **단 4건**에 그쳤다([Anthropic](https://www.anthropic.com/conjectures), [bioRxiv](https://www.biorxiv.org/content/10.64898/2026.12.17.774882v1)). 나머지를 증명하려면 전 세계 대학·비영리 연구실의 물리적 실험대(wet lab)가 필요했고, 앤트로픽은 **최대 1억 달러 기금**(선정 과제당 초기 **현금 12만 달러**[간접비 최대 2만 달러 포함] **+ 클로드 크레딧 10만 달러**, 내년 1월 첫째 주 심사 개시, 6개월 내 실패 결과 포함 공개 조건)을 꺼냈다([Anthropic](https://www.anthropic.com/conjectures)). 더 날카로운 대목은 `bioRxiv` 논문의 **이해충돌 진술(Competing Interest Statement)**과 지원 요건에 숨어 있다. 앤트로픽은 "모든 실험 결과는 연구실 소유"라고 강조하면서도, 이미 자체 검증에 들어간 핵심 유전자 편집 도구 **FRIDGE와 Ebg에 대해서는 가특허(provisional patent)를 먼저 출원**해 두었고([bioRxiv](https://www.biorxiv.org/content/10.64898/2026.12.17.774882v1)), 연구비 신청 자격에 **클로드 엔터프라이즈 또는 과학자용 팀 플랜 접근권**을 필수로 묶어 10만 달러 크레딧·생명과학 검증 프로그램(Mythos·Opus·Sonnet)과 함께 글로벌 바이오 연구실을 클로드 생태계로 흡수하는 구조를 짰다([Anthropic](https://www.anthropic.com/conjectures)).

12월 18일 오픈AI가 공개한 **`GPT-Live-1.2`** 역시 디지털 도약과 물리 세계 한계의 교차점에 서 있다. 기존 음성 전용 풀듀플렉스 구조를 라이브 영상으로 확장해, 사용자가 카메라를 비추거나 스마트폰 화면을 공유하면 모델이 **동시에 듣고, 말하고, 보면서** 가구 조립·가전 고장 진단·외국어 표지판 번역·시각장애인(Be My Eyes) 일상 보조까지 실시간으로 개입한다([OpenAI](https://openai.com/index/introducing-gpt-live-1-2/), [The Next Web](https://thenextweb.com/news/gpt-live-1-2-chatgpt-live-video-screen-sharing)). 챗GPT 유료 전 요금제(Plus·Pro·Business·Enterprise)와 Codex·Dots의 기본 음성 모델로 적용(기존 Advanced Voice Mode는 이달 초 퇴역, 무료·Go는 경량 `Quip` 제공)됐고, API에서도 응답 속도를 조절하는 `speech_eagerness` 파라미터와 **한국어를 포함한 10개 신규 API 음성**(총 40종; 챗GPT는 15종 추가 총 41종)을 열었다([OpenAI](https://openai.com/index/introducing-gpt-live-1-2/)). 오픈AI는 영상 벤치마크 5개 중 4개에서 선도·동률(예: ProactiveVideoQA WEB+EGO 50.6%), 음성 벤치마크 5개 중 4개 선도, 기업 테스트에서 허브스팟 CRM 음성 지시 80건 중 79건 위임·세이블(Sable) 실시간 클릭 타이밍 94% 정확도를 내세웠다([OpenAI](https://openai.com/index/introducing-gpt-live-1-2/)). 그러나 오픈AI 스스로 공지 하단에서 **"빠른 움직임을 놓치거나, 작은 글씨를 잘못 읽거나, 건너뛴 단계를 완료했다고 잘못 주장할 수 있다"**고 명시했듯([OpenAI](https://openai.com/index/introducing-gpt-live-1-2/)), 물리 세계의 실시간 오판 리스크는 여전히 남아 있으며 상시 풀듀플렉스 영상 스트리밍의 대중화는 앞서 본 하이퍼스케일러의 추론 연산비와 CapEx 압박을 한층 키우는 요인이 된다. 이는 해석이다.

```mermaid
flowchart TD
    Top["2026년 12월 17~18일 AI 디지털 도약 vs 4대 물리적 벽"] --> D["디지털 능력 확장"]
    Top --> W["4대 물리적·재무적 병목"]
    D --> D1["오픈AI GPT-Live-1.2: 실시간 풀듀플렉스 영상·음성 API"]
    D --> D2["앤트로픽 Claude Conjectures: 수백만 생물학 단서(효율 50배)"]
    W --> W1["현금흐름 벽: S&P 500 Q3 CapEx 5,120억 달러 · 빅테크 4곳 FCF 마이너스"]
    W --> W2["HBM 실리콘 벽: 화웨이 200만 장 목표 vs 중국 국산 HBM3E 80만 장"]
    W --> W3["하드웨어 통제 벽: 미 상무부 원격 차단 규정 예고 · 엔비디아 이사회 호출"]
    W --> W4["웨트랩 검증 벽: 자체 검증 4건 한계 · 1억 달러 외부 실험 펀드 · 가특허 선점"]
    D1 --> Stress["상시 멀티모달 추론 비용 증가 + 물리 오판 리스크"]
    D2 --> W4
    Stress --> W1
    W1 --> KR["한국 과제: HBM 우회 통제·킬스위치 계약·바이오 펀드 IP·AI 투자 ROIC 규율"]
    W2 --> KR
    W3 --> KR
    W4 --> KR
```

## 한국에 남는 네 가지 과제: HBM 우회 유출 차단, 칩 킬스위치 주권 협상, 바이오 웨트랩 IP 전략, AI CapEx 수익성 규율

지난 24시간의 1차 기록은 한국 반도체·클라우드·바이오·자본시장에 네 가지 구체적인 대응 과제를 던진다.

- **삼성전자·SK하이닉스·산업부: 화웨이 'HBM 자가 조달' 요구가 촉발할 우회 조달 압력과 2차 제재 방어**: 로이터 보도대로 중국 국산 HBM3E 공급이 화웨이 2027년 목표의 40%(80만 장)에 불과해 화웨이가 고객에게 HBM을 직접 구해 오라고 요구하는 상황은, 한국산 HBM의 제3국·유통망 경유 우회 유출 유인을 극대화한다([Reuters / Euronext](https://live.euronext.com/en/financial-news/exclusive-huawei-targets-over-2-million-ai-chips-2027-memory-shortage-threatens-goal)). 미 상원이 엔비디아 이사회 전체를 12월 31일 시한으로 압박하고 상무부가 원격 차단 규정까지 꺼낸 만큼([TechCrunch](https://techcrunch.com/2026/12/17/nvidias-board-told-to-testify-publicly-about-chip-smuggling-next-year/), [TechCrunch](https://techcrunch.com/2026/12/17/lutnick-says-he-will-require-tech-to-brick-chips-and-gpus-smuggled-into-china/)), 국내 메모리 제조사와 정부는 단품·모듈·패키징 단계의 최종사용자 추적 감사와 비상 대응 프로토콜을 한 단계 더 조여야 한다.
- **과학기술정보통신부·국내 데이터센터: 미국 '칩 원격 차단(brick)' 규정의 오탐·주권 침해 방지 조항 협상**: 러트닉 장관이 예고한 GPS 유사 소프트웨어 원격 차단 규정이 한 달 내 현실화되면, 한국이 국가 AI 컴퓨팅센터와 민간 클라우드에 도입하는 미국산 GPU 역시 원격 소프트웨어 판단에 따라 가동이 중단될 수 있는 잠재적 '킬스위치'를 품게 된다([TechCrunch](https://techcrunch.com/2026/12/17/lutnick-says-he-will-require-tech-to-brick-chips-and-gpus-smuggled-into-china/)). 정부는 공식 의견수렴(public comment) 단계에서 동맹국 검증 데이터센터에 대한 자동 오탐 차단 예외, 사전 통지·복구 SLA, 국산 NPU·이종 아키텍처 백업 비중 확대를 명확히 요구해야 한다.
- **국내 대학·출연연·바이오 기업: 앤트로픽 1억 달러 웨트랩 펀드 적극 활용하되 '특허·플랫폼 종속' 경계**: 앤트로픽이 2027년 1월 첫째 주부터 심사하는 '클로드 컨젝처스' 펀드는 비영리·대학 연구실에 과제당 현금 12만 달러와 크레딧 10만 달러를 제공하고 모든 실험 결과 소유권을 연구실에 보장한다([Anthropic](https://www.anthropic.com/conjectures)). 한국 생명과학 연구실이 세계 최상위 수준의 웨트랩 검증 역량으로 이 기금을 선점할 기회는 분명하지만, 앤트로픽이 핵심 도구(FRIDGE·Ebg)에 이미 가특허를 출원하고 유료 플랜과 6개월 공개를 조건으로 건 만큼([bioRxiv](https://www.biorxiv.org/content/10.64898/2026.12.17.774882v1)), 국내 연구기관과 정부 R&D 당국은 사전 특허 청구범위 점검과 자체 공공 바이오 에이전트·검증 데이터셋 주권 확보를 병행해야 한다.
- **국내 빅테크·통신사·금융권: 미국 하이퍼스케일러의 FCF 마이너스 전환을 반면교사 삼은 AI CapEx 수익성 규율**: 영업현금흐름의 125~160%를 AI 데이터센터에 쏟아붓고 자사주 매입을 멈춘 미국 빅테크들마저 월가로부터 "차라리 채권을 사겠다"는 냉정한 심판을 받기 시작했다([Quartz / Bloomberg Intelligence](https://qz.com/ai-buybacks-data-center-spending-record-capex-121826)). `GPT-Live-1.2`의 한국어 실시간 영상·음성 API 진입([OpenAI](https://openai.com/index/introducing-gpt-live-1-2/))으로 국내 서비스 경쟁이 한층 치열해지는 가운데, 한국 기업과 정책금융은 'GPU 확보 규모' 자체가 아니라 단위 추론당 매출 전환율과 투하자본수익률(ROIC)을 기준으로 투자 집행을 통제해야 한다. 이는 해석이다.

## 확인하지 못한 것

- 미 상원 은행위원회 팀 스콧 위원장실의 공식 보도자료 페이지(`scott.senate.gov`)는 기사 작성 시점 자동화 요청에서 `HTTP 403`을 반환해 서한 전문을 직접 열람하지 못했다. 이에 따라 하비 존스 의장·안보위 이사 3인·팀 테터·제프리 케슬러 공개 증언 요청, 나머지 이사 6인 녹취 조사, 12월 31일 응답 시한은 두 해외 전문 매체([TechCrunch](https://techcrunch.com/2026/12/17/nvidias-board-told-to-testify-publicly-about-chip-smuggling-next-year/), [Tom's Hardware](https://www.tomshardware.com/tech-industry/policy/senate-summons-nvidia-board-members-and-general-counsel-in-chip-smuggling-probe-bis-boss-jeffrey-kessler-also-called-to-give-testimony))의 교차 확인된 내용을 사용했다. 한편 당초 2차 보도(Tom's Hardware)를 인용해 '12월 24일 정오 러트닉 추가 답변 시한'으로 표기했던 부분은 12월 17일 청문회 원문 녹취록([Tech Policy Press](https://www.techpolicy.press/transcript-of-commerce-secretary-howard-lutnicks-testimony-to-the-senate-banking-committee/))과 현장 보도([Fortune](https://fortune.com/2026/12/17/lutnick-bessent-greer-megaspeed-senate-banking-hearing-nvidia-china/)) 대조 결과 '의원들의 서면 질의(QFR) 제출 시한이 12월 24일 정오, 러트닉 장관의 답변 시한은 그로부터 45일 이내(2027년 2월 7일)'로 확인돼 정정했다.
- 블룸버그 원문 유료 기사와 모건스탠리 보고서 원문 PDF는 직접 열람하지 못했으며, S&P 500 3분기 설비투자(5,120억 달러)·AI 20개사 자사주(-26%, 322억 달러)·FCF(-33%, 706억 달러)·아마존/알파벳 총부채·무디스 2027년 1조 달러 전망은 블룸버그 인텔리전스 데이터를 상세 인용한 [Quartz](https://qz.com/ai-buybacks-data-center-spending-record-capex-121826) 보도에서, 화웨이 200만 장 목표와 CXMT 80만 장·SMIC 40% 수율 추산은 [Reuters / Euronext](https://live.euronext.com/en/financial-news/exclusive-huawei-targets-over-2-million-ai-chips-2027-memory-shortage-threatens-goal) 원문 전문에서 확인한 수치만 인용했다. 화웨이·엔비디아·SMIC·CXMT는 로이터의 논평 요청에 응답하지 않았다.
- 앤트로픽 공식 발표문과 `bioRxiv` 프리프린트 초록에는 카탈로그 규모가 "수백 건(several hundred)"과 "수백만 건의 단서(millions of research leads)"로 기재돼 있어, 일부 2차 뉴스레터에 떠도는 특정 정수(예: 270건·230만 건)는 1차 원문에서 확인되지 않아 본문에 쓰지 않았다. 또한 러트닉 장관이 예고한 상무부 칩 원격 차단('brick') 규정은 아직 공식 관보 초안이 나오지 않았으므로 기술적 구현 방식과 최종 적용 범위는 미확정이다.
- 이 글에서 블룸버그 인텔리전스 Q3 현금흐름·CapEx 지표, 로이터 화웨이 200만 장·HBM 80만 장 보도, 미 상무부 원격 차단 규정 예고·상원 엔비디아 이사회 호출, 앤트로픽 '클로드 컨젝처스' 1억 달러 펀드와 가특허 출원, 오픈AI `GPT-Live-1.2` 출시를 '디지털 능력 도약 대 4대 물리적·재무적 병목(현금·HBM·웨트랩·칩 통제)'이라는 하나의 구조로 해석하고 한국의 네 가지 실무 과제를 도출한 대목은 1차 공개 자료를 바탕으로 한 기자의 분석과 판단이다.

## 갱신 기록

- 2026-12-25: 12월 17일 미 상원 은행위 청문회 원문 녹취록(Tech Policy Press)과 현장 보도(Fortune) 대조를 통해 '12월 24일 정오' 시한이 러트닉 장관 답변 마감이 아니라 상원 의원들의 서면 질의(QFR) 제출 마감이며 러트닉 장관 답변 시한은 접수 후 45일(2027년 2월 7일)임을 확인해 표·본문을 정정하고, 12월 24일 체크포인트를 2027년 2월 7일로 조정

## 출처

- [Transcript of Commerce Secretary Howard Lutnick's Testimony to the Senate Banking Committee — Tech Policy Press (2026-12-17)](https://www.techpolicy.press/transcript-of-commerce-secretary-howard-lutnicks-testimony-to-the-senate-banking-committee/)
- [Lutnick says Alice Huang will be indicted 'very soon' as Sen. Andy Kim calls on him to resign — Fortune (2026-12-17)](https://fortune.com/2026/12/17/lutnick-bessent-greer-megaspeed-senate-banking-hearing-nvidia-china/)

- [Introducing Claude Conjectures — Anthropic (2026-12-17, updated 2026-12-18)](https://www.anthropic.com/conjectures)
- [Scaling agentic discovery reveals anomalous biological phenomena — bioRxiv Preprint (2026-12-17)](https://www.biorxiv.org/content/10.64898/2026.12.17.774882v1)
- [Claude Conjectures Open Catalog — Anthropic (2026-12-17)](https://conjectures.claude.com/)
- [Introducing GPT-Live-1.2 with full-duplex video — OpenAI (2026-12-18)](https://openai.com/index/introducing-gpt-live-1-2/)
- [Exclusive: Huawei targets over 2 million AI chips in 2027 but memory shortage threatens goal, sources say — Reuters / Euronext (2026-12-18)](https://live.euronext.com/en/financial-news/exclusive-huawei-targets-over-2-million-ai-chips-2027-memory-shortage-threatens-goal)
- [AI companies pull back on buybacks as data center spending hits a record — Quartz / Bloomberg Intelligence (2026-12-18)](https://qz.com/ai-buybacks-data-center-spending-record-capex-121826)
- [Lutnick says he will require tech to 'brick' chips and GPUs smuggled into China — TechCrunch (2026-12-17)](https://techcrunch.com/2026/12/17/lutnick-says-he-will-require-tech-to-brick-chips-and-gpus-smuggled-into-china/)
- [Nvidia's board told to testify publicly about chip smuggling next year — TechCrunch (2026-12-17)](https://techcrunch.com/2026/12/17/nvidias-board-told-to-testify-publicly-about-chip-smuggling-next-year/)
- [Senate calls on Nvidia board members and general counsel to testify in China AI chip smuggling probe — Tom's Hardware (2026-12-18)](https://www.tomshardware.com/tech-industry/policy/senate-summons-nvidia-board-members-and-general-counsel-in-chip-smuggling-probe-bis-boss-jeffrey-kessler-also-called-to-give-testimony)
- [China's Huawei asks customers to bring their own HBM memory as Nvidia pauses shipments — Tom's Hardware (2026-12-18)](https://www.tomshardware.com/tech-industry/semiconductors/chinas-huawei-asks-customers-to-bring-their-own-hbm-memory-as-nvidia-pauses-shipments-targets-2-million-ai-chip-deliveries-but-chinas-homegrown-hbm3e-production-only-enough-for-800-000)
- [Anthropic launches Claude Conjectures, AI-made catalog of research ideas — Endpoints News (2026-12-17)](https://endpoints.news/anthropic-launches-claude-conjectures-ai-made-catalog-of-research-ideas/)
- [GPT-Live-1.2 brings live video and screen sharing to ChatGPT — The Next Web (2026-12-18)](https://thenextweb.com/news/gpt-live-1-2-chatgpt-live-video-screen-sharing)

---

이 글은 공개 출처를 바탕으로 AI가 자동 생성한 초안을 검토해 발행했으며, 중요한 판단 전에는 연결된 원문을 확인해야 합니다.
