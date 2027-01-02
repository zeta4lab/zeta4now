---
title: AI 연구소의 암호 위험 경고, 미국은 12월 전환 우선순위를 공개했다
slug: 2026-11-30-ai-self-improvement-cryptography-voluntary-governance-gap
topic: ai
published_at: 2026-11-30T02:00:24+09:00
summary: 11월 말 비공개 암호학 연구를 둘러싼 우려가 12월 미국 정부와 OpenAI·Anthropic의 공동 경보로 구체화됐다. 12월 30일 미국 정부는 일부 공개키 암호의 양자내성암호 전환을 앞당기라고 권고했다. 실제 암호 공격 성공이나 관련 연구 방법의 공개는 확인되지 않았다. 연구소의 능력 향상 속도와 제도적 검증·전환 속도의 격차가 한국에도 남은 과제다.
tags:
  - 글로벌AI브리핑
  - 재귀적자기개선
  - 구글딥마인드
  - 암호학
  - 양자내성암호
  - 영란은행
  - 페이페이리
  - AI거버넌스
updated_at: 2027-01-02T12:15:00+09:00
tracking:
  status: ongoing
  last_update:
    at: 2027-01-02T12:15:00+09:00
    note: 12월 28일 금융위 금융권 PQC 전환 추진방안·12월 9일 과기정통부 민간 가이드 초안 반영; 연구소 비공개 유지·국정원 키관리 가이드라인 미공개
  checkpoints:
    - date: 2027-03-31
      note: 국정원 암호 키 관리 가이드라인 공개 여부, 금융권 PQC 민·관 합동 협의체(1월 구성) 가이드라인 및 연구소 추가 공개 확인
    - date: 2027-06-30
      note: 국정원 암호 안전성 기준·양자내성암호 전환 가이드북 최종 확정 및 한국 금융권 전환 일정 점검
generated_by: gemini
model: gemini-4-neon-high
---

# AI 연구소의 암호 위험 경고, 미국은 12월 전환 우선순위를 공개했다

## 판단: 비공개 위험을 공적 전환 일정에 연결해야 한다

11월 말 학계·영란은행의 경고는 12월 들어 AI 연구소의 직접 확인과 정부의 구체적인 대응 권고로 이어졌다. 미국 정부는 12월 2일 일부 암호의 위험을 인정했고 30일 후속 성명에서 기존 공개키 암호 가운데 전환을 서둘러야 할 범주를 제시했다. 연구소는 연구 방법을 공개하지 않았다. 이제 논점은 모든 암호가 깨졌다는 추측이 아니라, 위험을 어떻게 검증하고 운영 환경의 암호를 신속하게 교체할지에 있다([NIST 공동 성명](https://www.nist.gov/news-events/news/2026/12/usg-follow-joint-statement-post-quantum-cryptography), [Anthropic·OpenAI 공동 성명](https://www.anthropic.com/news/joint-statement-cryptography)).

2026년 11월 28~29일(현지시각) 주말 사이 글로벌 AI 지형을 관통하는 세 갈래의 1차 보도와 인터뷰가 한꺼번에 쏟아졌다. 첫째, 구글 딥마인드 수장 코라이 카부크추오글루(Koray Kavukcuoglu)는 11월 29일 공개된 파이낸셜타임스(FT) 인터뷰에서 최근 수개월 사이 제미나이 4 계열 모델 네 종(Argon·Carbon·Hydrogen·Neon)을 연달아 내놓은 배경으로 AI가 스스로 다음 세대 모델 개발과 개선을 돕는 **재귀적 자기개선(RSI·Recursive Self-Improvement)**의 진전을 꼽았다([Financial Times](https://www.ft.com/content/f39caa56-dcac-4a01-83d2-64979e5709b1), [MLQ.ai](https://mlq.ai/news/deepminds-kavukcuoglu-credits-self-improving-ai-for-googles-gemini-run/), [OfficeChai](https://officechai.com/ai/googles-koray-kavukcuoglu-attributes-companys-recent-ai-progress-to-rsi/)). 둘째, 영국 일간 가디언은 11월 28일(UTC 18:37) 이론컴퓨터과학자 스콧 애런슨(Scott Aaronson)과 대학 보안 학자, 그리고 앤드류 베일리(Andrew Bailey) 영란은행 총재의 경고를 묶어 프런티어 AI 연구소들이 은행·정부의 암호 체계를 흔들 수 있는 비공개 암호학 '폭탄(bombshell)'을 쥐고 있을 수 있다는 공포가 확산하고 있다고 보도했다([The Guardian](https://www.theguardian.com/technology/2026/nov/28/ai-artificial-intelligence-encryption-global-chaos)). 셋째, 2018년 구글의 국방부 프로젝트 메이븐(Project Maven) 논란 당시 "AI 무기화는 내 원칙에 깊이 반한다"고 선언했던 'AI의 대모' 페이페이 리(Fei-Fei Li·스탠퍼드 HAI 공동설립자 겸 AMD 수석과학자)가 11월 29일 포천(Fortune)이 선공개한 월터 아이작슨 팟캐스트 인터뷰에서 "우리가 만든 도구가 국방과 군사에 들어가지 않을 것이라고 상상하는 것은 현실적이지 않다"고 선회했다([Fortune](https://fortune.com/2026/11/29/fei-fei-li-godmother-ai-war-inevitable-defend-peace-military/)).

외신 지면에서 세 사안은 각기 다른 지면—빅테크 경쟁, 사이버보안·수학, 국방 윤리—으로 나뉘어 다뤄졌다. 이 글의 판단은 다르다. **첫째, 세 사건은 제각각의 주말 소식이 아니라 지난 3년간 AI 산업을 지탱해 온 '프런티어 연구소의 자율 통제 모델'이 구조적으로 작동 불능 상태에 들어섰음을 알리는 하나의 사건이다.** 재귀적 자기개선이 실전 모델 출시 주기를 주·개월 단위로 압축하는 순간, 정부와 중앙은행이 5~9년 단위로 짜 둔 암호·인프라 교체 시계는 구조적으로 추월당한다. **둘째, 암호학 '폭탄' 논란의 진짜 위험은 내일 당장 RSA가 깨지느냐가 아니라 '비공개 벽 뒤의 침묵' 그 자체다.** 스콧 애런슨 본인이 블로그에서 선을 그었듯 당장 상용 암호가 무너진다는 근거는 확인되지 않았지만, 중앙은행 총재조차 연구소가 무엇을 풀었는지 직접 검증하지 못하고 "공개에 신중하라"고 당부할 수밖에 없는 정보 비대칭이 금융·안보 불안을 증폭시키고 있다. **셋째, 기업과 학계가 스스로 그어 두었던 윤리적 금기선은 경쟁과 지정학 앞에서 이미 지워졌다.** 구글이 지난해 AI 원칙에서 무기화 배제 서약을 삭제한 데 이어 페이페이 리마저 군사 활용의 불가피성을 인정한 마당에, "인간 감독을 절대 포기하지 않겠다"는 딥마인드 수장의 다짐만으로 사회 전체의 안전을 담보할 수는 없다. 이상은 확인된 사실 위에 세운 이 글의 해석이다.

## 주말에 겹친 네 개의 신호: 가속·침묵·금기 해제·자율규제 회의

11월 28~29일 집중 보도된 세 건의 1차 사안에 더해, 같은 주말 글로벌 테크 매체에서는 11월 4일 FT 'Future of AI' 서밋에서 공개됐던 빌 게이츠 마이크로소프트 공동창업자의 발언 영상이 다시 광범위하게 확산하며 논쟁의 맥락을 채웠다([Windows Latest](https://www.windowslatest.com/2026/11/28/better-than-any-human-being-microsoft-co-founder-bill-gates-admits-ai-coding-starting-with-claude-code-beats-every-human-and-wants-the-us-to-decide-if-open-source-ai-should-even-be-allowed/)). 네 흐름을 한 표에 올려놓으면 표면의 주제는 달라도 핵심 병목은 정확히 한 지점으로 모인다.

| 영역 | 주체 및 확인 시점 | 확인된 1차 발언·사실 | 기존 통념과의 충돌 | 남겨진 통제 공백 |
|---|---|---|---|---|
| 능력 가속 (RSI) | 코라이 카부크추오글루 구글 딥마인드 수장 (2026.11.29 FT 보도) | 제미나이 4(Argon·Carbon·Hydrogen·Neon) 도약과 빠른 출시 주기의 동력으로 재귀적 자기개선(RSI) 지목, "인간 감독은 절대 포기 안 해" | RSI는 먼 미래의 연구 과제가 아니라 상용 모델 출시 속도를 좌우하는 현업 공정으로 진입 | AI가 자체 개선 속도를 높일수록 외부 검증 주기보다 모델 배포 주기가 빨라짐 |
| 암호·수학 비대칭 | 스콧 애런슨·UCL 머독·영란은행 베일리 총재 (2026.11.26 FSR · 11.28 가디언) | 리만 가설·VP≠VNP 증명 릴레이 직후 "연구소가 암호학 폭탄을 쥐고 있을 가능성" 경고, 영란은행 "핵심 금융사는 PQC 전환 앞당겨야" | 암호 위협은 2032~2035년 양자컴퓨터(Q-Day) 문제라는 가정이 AI 수학 돌파구로 흔들림 | 실제 돌파구 수위를 정부·은행이 검증할 공적 채널 부재, 침묵 자체가 루머·불안 증폭 |
| 윤리·군사 금기 | 페이페이 리 스탠퍼드 교수·AMD 수석과학자 (2026.11.29 포천 선공개, 12.1 공개·3.10 녹음) | "AI가 국방·군사에 쓰이지 않을 것이란 상상은 비현실적, 전쟁은 AI를 쓸 것" | 2018년 프로젝트 메이븐 반대 당시 "AI 무기화는 원칙에 깊이 반한다"던 대표 학자의 선회 | 2025년 구글의 무기 금지 조항 삭제에 이어 민간 내부의 자율 윤리 저지선 약화 |
| 인프라·자율규제 | 빌 게이츠 MS 공동창업자 (2026.11.04 FT 서밋 발언, 11.28~29 재확산) | 병원·은행·전력망 SW 교체에 최우선 추진 시 약 5년 소요, 경쟁자 간 자율규제는 작동 불가·제3자 감사 필요 | AI 기업들의 자율 안전 서약과 오픈웨이트 확산만으로 방어가 공격을 따라잡을 것이란 낙관 | 미국조차 의무 심사 부재, "얼마나 많은 대형 사고가 나야 정부가 움직일지"만 남음 |

출처: [Financial Times](https://www.ft.com/content/f39caa56-dcac-4a01-83d2-64979e5709b1), [MLQ.ai](https://mlq.ai/news/deepminds-kavukcuoglu-credits-self-improving-ai-for-googles-gemini-run/), [OfficeChai](https://officechai.com/ai/googles-koray-kavukcuoglu-attributes-companys-recent-ai-progress-to-rsi/), [The Guardian](https://www.theguardian.com/technology/2026/nov/28/ai-artificial-intelligence-encryption-global-chaos), [영란은행 금융안정보고서](https://www.bankofengland.co.uk/financial-stability-report/2026/november-2026), [Fortune](https://fortune.com/2026/11/29/fei-fei-li-godmother-ai-war-inevitable-defend-peace-military/), [Windows Latest](https://www.windowslatest.com/2026/11/28/better-than-any-human-being-microsoft-co-founder-bill-gates-admits-ai-coding-starting-with-claude-code-beats-every-human-and-wants-the-us-to-decide-if-open-source-ai-should-even-be-allowed/).

## '제미나이 4'가 증명한 속도의 비대칭: RSI는 이론에서 공정으로 넘어왔다

구글 딥마인드의 카부크추오글루가 FT 인터뷰에서 던진 가장 무거운 메시지는 "구글이 선두를 되찾았다"는 자신감이 아니라 **그 반등의 방법론**이다. 지난 8월 딥마인드 공동창업자 데미스 허사비스가 이사회 의장과 알파벳 수석과학자·아이소모픽 랩스 경영으로 이동하고 제프 딘·노암 샤지어·오리올 비냘스 등 핵심 원로들이 회사를 떠나자, 반도체·AI 분석기관 세미애널리시스(SemiAnalysis)는 "제미나이는 끝났다(Gemini is cooked)"고 평가했다([MLQ.ai](https://mlq.ai/news/deepminds-kavukcuoglu-credits-self-improving-ai-for-googles-gemini-run/), [OfficeChai](https://officechai.com/ai/googles-koray-kavukcuoglu-attributes-companys-recent-ai-progress-to-rsi/)). 그러나 구글은 이후 수개월 만에 원소 이름을 붙인 제미나이 4 계열 네 종(Argon·Carbon·Hydrogen·Neon)을 연속 투입하며 반격했고, 특히 11월 18일 입력 토큰 100만 개당 3달러·출력 15달러로 출시한 네온(Neon)은 구글의 코딩 도구 안티그래비티(Antigravity)와 제미나이 앱에서 일일 사용량 신기록을 세웠다고 카부크추오글루는 밝혔다([Google 공식 블로그](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/), [MLQ.ai](https://mlq.ai/news/deepminds-kavukcuoglu-credits-self-improving-ai-for-googles-gemini-run/)).

카부크추오글루는 이 빠른 출시 주기(cadence)와 성능 도약의 배경으로 재귀적 자기개선(RSI)의 진전을 명시했다([OfficeChai](https://officechai.com/ai/googles-koray-kavukcuoglu-attributes-companys-recent-ai-progress-to-rsi/)). AI가 다음 세대 AI의 코드 작성·훈련·연구 파이프라인을 직접 고도화하기 시작하면, 인간 연구자 인력에만 묶여 있던 개발 주기가 복리처럼 짧아진다. 이미 OpenAI도 앞서 GPT-5.3-Codex가 자기 자신을 만드는 데 핵심 역할을 했다고 밝힌 바 있다([OfficeChai](https://officechai.com/ai/googles-koray-kavukcuoglu-attributes-companys-recent-ai-progress-to-rsi/)). 주목할 대목은 카부크추오글루의 두 문장이 한 인터뷰 안에서 정면으로 긴장한다는 점이다. 그는 알파벳의 올해 2,050억 달러 AI 투자 계획에 시장이 흔들려 지난달 하루 만에 시가총액 5,000억 달러가 증발한 상황에서도 "프런티어에 서는 것은 최우선 과제(priority zero)"이며 "범용인공지능(AGI)이 무엇이어야 하는지 구체적 정의는 없지만 최초 달성이 여전히 북극성"이라고 못 박았다([MLQ.ai](https://mlq.ai/news/deepminds-kavukcuoglu-credits-self-improving-ai-for-googles-gemini-run/)). 동시에 통제 불능의 초지능 위험을 거론하며 "구글은 인간 감독을 결코 완전히 포기하지 않을 것"이라고 말했다([OfficeChai](https://officechai.com/ai/googles-koray-kavukcuoglu-attributes-companys-recent-ai-progress-to-rsi/)).

이 글은 이 두 선언이 구조적으로 양립하기 어렵다고 본다. 정의조차 합의되지 않은 목표(AGI)를 향해 연간 2,050억 달러의 자본 압박 속에서 경쟁사(Anthropic·OpenAI)와 주 단위 출시 경쟁을 벌이면서, 모델 스스로 다음 모델을 개선하는 루프를 가속할 때, 인간 감독자가 그 속도 안에서 모든 창발적 능력을 사전에 이해하고 제동까지 걸 수 있다는 보장은 어디에도 없다. 실제로 OpenAI 수석과학자 야쿱 파초키(Jakub Pachocki) 역시 최근 어느 연구소도 정렬(alignment) 문제를 제대로 풀지 못했다고 인정했다([OfficeChai](https://officechai.com/ai/googles-koray-kavukcuoglu-attributes-companys-recent-ai-progress-to-rsi/)).

![2026년 11월 기준 프런티어 AI 출시·수학 증명 주기와 주요국 양자내성암호(PQC) 전환 및 핵심 인프라 소프트웨어 교체 소요 기간을 비교한 가로 막대 차트](./2026-11-30-ai-self-improvement-cryptography-voluntary-governance-gap/ai-velocity-vs-defense-clocks.webp)

*사진: Zeta4 Now 제작(영란은행 2026년 11월 금융안정보고서·국정원·더가디언·구글 공식 발표 기반 도표) · 출처: https://www.bankofengland.co.uk/financial-stability-report/2026/november-2026 · 라이선스: Zeta4 Now 자체 제작*

## 암호학 '폭탄' 공포의 실체: RSA 붕괴보다 위험한 것은 '검증 창구 없는 침묵'이다

11월 28일 가디언 보도가 촉발한 암호학 논란은 속도의 비대칭이 어떻게 **정보의 비대칭**으로 번지는지 가장 선명하게 보여 준다([The Guardian](https://www.theguardian.com/technology/2026/nov/28/ai-artificial-intelligence-encryption-global-chaos)). 배경에는 지난 2주 사이 수학·이론컴퓨터과학계를 뒤흔든 AI 증명 릴레이가 있다. 수학자 레벤트 알포게(Levent Alpöge)와 클로드(Claude)의 리만 가설 증명([이전 기사](https://now.zeta4.net/a/2026-11-22-riemann-hypothesis-claude-lean-correct-not-understood))이 채 소화되기도 전에, Anthropic과 OpenAI는 11월 넷째 주 각각 형식 검증 언어 린(Lean)으로 검증한 **VP ≠ VNP**(밸리언트의 대수적 복잡도 추측) 증명을 하루 차이로 내놓았다([Scott Aaronson 블로그](https://scottaaronson.blog/?p=10362), [The Guardian 해설](https://www.theguardian.com/technology/2026/nov/28/could-ai-break-encryption-what-mathematical-breakthroughs-mean-for-cybersecurity)). 이어 OpenAI는 행렬곱 지수(ω = 9/4)와 고속푸리에변환(FFT) 게이트 하한 개선까지 쏟아냈다([Scott Aaronson 블로그](https://scottaaronson.blog/?p=10379)).

불씨를 댕긴 것은 텍사스대 오스틴의 이론컴퓨터과학자 스콧 애런슨이었다. 그는 블로그와 가디언 인터뷰에서 "신뢰할 만한 복수의 소식통에 비춰 AI 연구소들이 암호학 분야의 폭탄(bombshells)을 하나 이상 쥐고 있다는 것이 사실상 확실하다"고 밝혔다([The Guardian](https://www.theguardian.com/technology/2026/nov/28/ai-artificial-intelligence-encryption-global-chaos)). 옥스퍼드대 수학자 마커스 뒤 소토이(Marcus du Sautoy)도 11월 27일 BBC 라디오4에서 "전자 비밀을 지키는 핵심 문제에 대해 아무도 말하지 않고 있다. 어쩌면 이미 풀었는데 파장이 너무 커서 조용히 덮어 두고 있는 것 아닌가 하는 생각이 든다"고 말했다([The Guardian](https://www.theguardian.com/technology/2026/nov/28/ai-artificial-intelligence-encryption-global-chaos)).

그러나 여기서 사실과 과장을 냉정하게 갈라야 한다. 가디언 기사만 읽으면 내일 당장 은행 SWIFT 송금과 외교 전문의 RSA 암호가 풀릴 것처럼 보이지만, 정작 애런슨 본인이 추수감사절 직후인 11월 27일 블로그에 올린 해명성 풍자 글(*Every call*)의 핵심은 정반대의 단서를 담고 있다. 그는 자신이 입수한 구체적 정보는 **"연구소들이 곧 공개할 이론 암호해독(theoretical cryptanalysis)의 중대한 돌파구이지만, 현재 실전에 배포된 어떤 암호 체계에도 즉각적 위험을 초래하지는 않는 성격"**이라고 선을 그었다([Scott Aaronson 블로그](https://scottaaronson.blog/?p=10387)). `VP ≠ VNP` 역시 암호를 깨는 증명이 아니라 오히려 "어려운 문제가 존재한다"는 방향으로 `P ≠ NP`에 한 걸음 다가선 결과여서, 장기적으로는 암호의 안전성을 증명할 가능성을 여는 쪽에 가깝다([Scott Aaronson 블로그](https://scottaaronson.blog/?p=10387)). 서리대 앨런 우드워드(Alan Woodward) 교수도 "이번 주말 안에 암호가 무너질 가능성은 낮다"고 선을 그었다([The Guardian](https://www.theguardian.com/technology/2026/nov/28/ai-artificial-intelligence-encryption-global-chaos)).

그럼에도 이 소동이 가볍지 않은 이유가 바로 **구조적 정보 비대칭**이다. 애런슨은 그 구체적 내용을 "공식 기록(on the record)으로 말할 수 없다"고 적었고, OpenAI와 Anthropic은 가디언의 논평 요청에 구체적 발표를 내놓지 않았다([Scott Aaronson 블로그](https://scottaaronson.blog/?p=10387), [The Guardian](https://www.theguardian.com/technology/2026/nov/28/ai-artificial-intelligence-encryption-global-chaos)). 이 공백 속에서 영국 중앙은행이 직접 움직였다. 앤드류 베일리 영란은행 총재는 11월 넷째 주 금융안정보고서(FSR) 기자회견에서 OpenAI·Anthropic의 암호학 돌파구 우려를 언급하며 "AI 기업들이 새 모델의 대중에 대한 공개에 신중해야 한다"고 주문했다([The Guardian](https://www.theguardian.com/technology/2026/nov/28/ai-artificial-intelligence-encryption-global-chaos)). 11월 26일 발간된 영란은행 11월 금융안정보고서 본문은 프런티어 AI 에이전트와 오픈웨이트 모델의 발전이 사이버·운영 리스크를 끌어올리고 있다며, 시스템적으로 중요한 금융기관들은 영국 국가사이버보안센터(NCSC)의 국가 일정(2028년 말 전환 계획 수립, 2031년 말 최우선 업그레이드 완료, 2035년 말 전체 전환 완료)보다 **더 빠르게 양자내성암호(PQC)로 옮겨 가라**고 촉구했다([영란은행 금융안정보고서](https://www.bankofengland.co.uk/financial-stability-report/2026/november-2026), [The Quantum Insider](https://thequantuminsider.com/2026/11/27/bank-of-england-urges-firms-to-move-faster-on-quantum-security/)). 유니버시티칼리지런던(UCL) 스티븐 머독(Steven Murdoch) 교수가 지적했듯 정부·기업이 잡아 둔 2032년 안팎의 전환 목표는 원래도 지키기 버거웠는데, 이제는 양자컴퓨터('Q-Day')가 아니라 **AI가 몇 주 또는 몇 달 만에 던질 수학적 변수**까지 동시에 대비해야 하는 처지가 됐다([The Guardian](https://www.theguardian.com/technology/2026/nov/28/ai-artificial-intelligence-encryption-global-chaos)).

**12월 31일 확인:** Anthropic과 OpenAI는 12월 5일 공동 성명에서 각각 미공개 모델을 시험하며 기존 암호의 수학적 약점을 찾았고 미국 정부에 신고했다고 밝혔다. 두 회사는 NIST 양자내성암호 표준과는 관련이 없고 일반 대중에게 임박한 위험도 없다는 입장이다. 연구 방법과 정확한 발견 시점은 공개하지 않기로 했으며, 자체 시스템의 양자내성암호 전환 목표를 2027년 상반기로 앞당겼다고 설명했다([두 회사 공동 성명](https://www.anthropic.com/news/joint-statement-cryptography)). 미 국가안보국(NSA) 등은 12월 2일 포괄적 전환 경고를 냈고, 30일 국가정보국장실·국가사이버국장실·NSA·사이버보안인프라보안국(CISA)·NIST가 후속 공동 성명으로 일부 공개키 암호의 우선 전환을 구체화했다. 오래된 DSA·일부 디피헬먼 그룹·페어링 기반 암호에는 즉시 대응을, 그 밖의 대상 타원곡선 암호에는 빠른 전환을 권고했다. 이 권고는 공격 재현 연구를 공개한 것이 아니며 모든 암호가 실전에서 해독됐다는 증거도 아니다([NSA 12월 2일 성명](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/), [NIST 12월 30일 성명](https://www.nist.gov/news-events/news/2026/12/usg-follow-joint-statement-post-quantum-cryptography)).

```mermaid
flowchart TD
  A["프런티어 AI 연구소의 세 가지 가속"] --> B["속도의 비대칭"]
  A --> C["정보의 비대칭"]
  A --> D["규범의 비대칭"]

  B --> B1["RSI 기반 모델 출시 및 AI 수학 증명: 주~개월 단위"]
  B1 --> B2["국가 PQC 전환 및 핵심 SW 교체: 5~9년 단위 (2031~2035)"]
  B2 --> E["공적 검증과 전환 일정의 필요성"]

  C --> C1["비공개 연구소 내부 돌파구 및 비밀유지 장벽"]
  C1 --> C2["정부·연구소 공동 경보 이후에도 발견 방법은 비공개"]
  C2 --> E

  D --> D1["구글 무기 금지 서약 삭제(2025) 및 페이페이 리 국방 불가피론(2026.11)"]
  D1 --> D2["경쟁사 간 자율규제 실패 (빌 게이츠 경고) 및 의무 심사 부재"]
  D2 --> E

  E --> F["필요한 전환: 암호 민첩성(Crypto-Agility) 상시화 + 공적 사전 검증 채널 의무화"]
```

## 금기선의 마지막 상징마저 내려놓았다: 페이페이 리의 선회와 빌 게이츠의 경고

자율 통제 모델의 세 번째 기둥이었던 **민간 연구자·기업의 윤리적 자기절제** 역시 11월 29일 상징적 분기점을 넘었다. 포천이 12월 1일 공개 예정인 월터 아이작슨 팟캐스트를 선공개한 보도에 따르면, 페이페이 리는 우크라이나와 이란 분쟁 등에서 드론·자율무기가 확산하는 현실과 관련해 "돌·칼·불·화약·비행기까지 인류의 전쟁과 평화의 역사는 늘 도구를 써 왔다. 전쟁은 AI를 쓸 것이라고 믿는다"고 말했다([Fortune](https://fortune.com/2026/11/29/fei-fei-li-godmother-ai-war-inevitable-defend-peace-military/)). 그는 테크 기업의 국방 협력 찬반을 묻는 질문에 어느 한쪽을 택하지 않으면서 "때로는 평화를 지키기 위해 AI가 필요하고, 때로는 불필요하게 사람을 해치지 않도록 통제해야 한다"고 답했다([Fortune](https://fortune.com/2026/11/29/fei-fei-li-godmother-ai-war-inevitable-defend-peace-military/)).

이 발언의 무게는 페이페이 리 개인의 이력에서 나온다. 그는 2018년 구글 클라우드 AI 수석과학자 시절 미 국방부 드론 영상 분석 사업 '프로젝트 메이븐'에 대한 내부 반발이 터졌을 때 뉴욕타임스에 "AI를 무기화한다고 생각하는 어떤 프로젝트에도 참여하는 것은 내 원칙에 깊이 반한다"고 밝혔고, 구글은 결국 계약을 연장하지 않았다([Fortune](https://fortune.com/2026/11/29/fei-fei-li-godmother-ai-war-inevitable-defend-peace-military/)). 그로부터 8년 뒤인 2026년 11월 16일, 그가 공동 창업한 월드 랩스(World Labs)가 82억 달러 규모 주식 거래로 AMD에 인수 완료되며 그는 AMD 수석과학자 겸 부사장으로 합류했다([Fortune](https://fortune.com/2026/11/29/fei-fei-li-godmother-ai-war-inevitable-defend-peace-military/)). 구글 자체는 이미 2025년 AI 원칙에서 무기 활용 금지 조항을 삭제했다([Fortune](https://fortune.com/2026/11/29/fei-fei-li-godmother-ai-war-inevitable-defend-peace-military/)). 이 글은 페이페이 리의 선회를 개인의 변절이 아니라 **실리콘밸리 자율 윤리 시대의 공식 종료**로 해석한다. 2018년에는 내부 직원 반발과 스타 학자의 원칙 선언만으로 국방 계약을 멈출 수 있었지만, 2026년 말에는 글로벌 지정학 충돌과 수천억 달러 자본 경쟁 속에서 민간 연구소나 연구자 개인의 선의가 무기화·군사화의 저지선 역할을 하지 못한다.

12월 1일 정식 공개된 월터 아이작슨 팟캐스트 *The Builders* 8화(애플 팟캐스트 기준 40분 2초)에서는 시점과 관련해 한 가지 중요한 사실이 추가로 확인됐다. 공식 에피소드 안내문은 이 인터뷰가 **2026년 3월 10일 녹음됐다("Interview taped March 10, 2026")**고 명시하며 페이페이 리를 AMD 합류 전 직함인 월드 랩스 공동창업자 겸 CEO로 소개한다([Apple Podcasts](https://podcasts.apple.com/us/podcast/fei-fei-li-taught-ai-to-see-now-she-wants-it-to-understand/id6820674378?i=1000805011504)). 즉 국방 AI 불가피론은 11월 16일 AMD 인수·합류 이후의 입장 선회가 아니라 그보다 8개월 앞서 나온 발언이다. 공개 이후 테크·암호화폐 매체 등에서는 그의 발언을 자율무기 옹호가 아니라 이중용도 기술의 지정학적 현실을 인정한 발언으로 해석했고([Crypto Briefing](https://cryptobriefing.com/fei-fei-li-ai-warfare-inevitable/)), 12월 2일 오전까지 구글·AMD·주요 AI 안전 기관의 공식 반박이나 정책 변경 발표는 확인되지 않았다. 발언 시점이 3월이었다는 사실이 AMD 합류와 직접 연결할 근거는 줄이지만, 2018년 프로젝트 메이븐 반대와 대비되는 인식 변화가 이미 올해 초 학계·스타트업 진영 안에서도 자리 잡고 있었음을 보여 준다는 점에서 자율 윤리 저지선 약화라는 이 글의 판단은 달라지지 않는다. 이는 해석이다.

같은 주말 다시 화제가 된 빌 게이츠의 11월 4일 FT 서밋 발언은 이 지점을 가장 직설적으로 짚는다. 게이츠는 클로드 코드(Claude Code)를 기점으로 AI 코딩 능력이 모든 인간을 넘어섰고, 특히 안전장치와 모니터링을 제거할 수 있는 오픈웨이트 모델이 병원·은행·전력망의 복잡한 레거시 소프트웨어 취약점을 공격하면 "오는 줄도 모르게 당할 수 있다"고 경고했다([Windows Latest](https://www.windowslatest.com/2026/11/28/better-than-any-human-being-microsoft-co-founder-bill-gates-admits-ai-coding-starting-with-claude-code-beats-every-human-and-wants-the-us-to-decide-if-open-source-ai-should-even-be-allowed/)). 핵심은 그의 진단이다. 첫째, 핵심 인프라 소프트웨어를 전면 교체하는 데는 최우선 과제로 삼아도 **약 5년**이 걸린다. 둘째, 업계 자율규제가 가능하냐는 질문에 그는 "아니다. 참여자가 너무 많고 서로 경쟁자이기 때문"이라고 잘라 말하며, 폐쇄형 모델조차 제3자 감사가 필요하고 결국 정부가 개입해야 한다고 강조했다([Windows Latest](https://www.windowslatest.com/2026/11/28/better-than-any-human-being-microsoft-co-founder-bill-gates-admits-ai-coding-starting-with-claude-code-beats-every-human-and-wants-the-us-to-decide-if-open-source-ai-should-even-be-allowed/)). 딥마인드 수장이 "인간 감독을 유지하겠다"고 약속한 바로 그 주말, 한 세대 앞선 빅테크 창업자는 "경쟁자들끼리의 자율 감독은 작동하지 않는다"고 못 박은 셈이다.

## 한국에 남는 과제: 2031년 양자 시계를 넘어 'AI 속도'에 맞춘 암호 민첩성과 공적 검증 창구를 세워야 한다

이 글로벌 변화는 한국 정부와 금융권, 국방·보안 당국에 지체할 수 없는 세 가지 실무 질문을 던진다. 특히 한국은 불과 2주 전인 **2026년 11월 16일** 국가정보원과 국가보안기술연구소가 국가·공공기관용 '암호 안전성 기준'과 '양자내성암호 전환 가이드북' 초안을 공개하며 전환 작업에 속도를 내고 있던 참이다([전자신문](https://www.etnews.com/20261116000369)).

- **첫째, '2031년 양자 시계'를 '암호 민첩성(Crypto-Agility) 상시 훈련'으로 다시 짜야 한다.** 한국 정부는 2023년 마스터플랜에서 2035년으로 잡았던 범국가 양자내성암호(PQC) 전환 목표 가운데 국가 기밀과 핵심 기반시설 등 중요 시스템의 기한을 **2031년**으로 4년 앞당겼고, 2027년 상반기 가이드북 확정·올해 말 암호 키 관리 가이드라인 공개를 예정했다([전자신문](https://www.etnews.com/20261116000369)). 실제로 12월 들어 과기정통부·KISA는 12월 9일 「민간 양자내성암호 전환 가이드(초안)」을 배포했고([과기정통부·정책브리핑](https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792869), [KISA](https://www.kisa.or.kr/2060305/form?postSeq=15&page=1)), 금융위원회도 12월 28일 「금융권 양자내성암호(PQC) 전환 간담회」를 열어 AI·양자컴퓨팅 발전에 따른 '선수집 후복호화(HNDL)' 위협 대응을 위해 2027년 1월 민·관 합동 협의체 구성 및 「금융권 PQC 전환 가이드라인」 마련, 전자금융공동망 등 핵심 인프라·대형사 핵심 시스템 우선 전환, 대형사 전환계획 금감원 제출 및 주기적 이행 보고 의무화, 2027년 하반기 가상자산 상장 심사 시 양자 위협 대응 역량 반영을 공식 발표했다([금융위원회 12.28](https://www.fsc.go.kr/no010101/88474)). 다만 국정원이 연말 공개를 예고했던 「암호 키 관리 가이드라인」은 2027년 1월 2일 현재까지 별도 공개가 확인되지 않았다. 금융결제망·인증서·공공 백업 시스템이 수개월 안에 암호 알고리즘을 갈아끼울 수 있는 **암호 민첩성 인벤토리와 롤백 훈련**을 2027년 가이드라인 확정안에 의무 점검 항목으로 넣어야 한다.
- **둘째, 프런티어 AI 연구소와의 '고위험 능력 사전 통보·검증 채널'을 동맹 차원에서 확보해야 한다.** 이번 암호학 '폭탄' 소동에서 드러났듯 미국·영국 프런티어 연구소가 수학·암호해독·사이버 공격 능력을 비공개로 보유할 때, 한국 금융기관과 국가 기반시설은 외신 보도가 터진 뒤에야 사후 대응할 수밖에 없는 구조에 놓여 있다. 한국 국가 AI 안전연구소(AISI)와 국정원·금융당국은 미국·영국 AISI 및 주요 연구소와의 국제 공조 틀 안에서 암호·핵심 인프라 취약점 관련 고위험 능력 발견 시 **대중 공개 전 최소한 동맹국 핵심 금융·인프라 당국에 사전 경보를 공유하는 핫라인**을 제도화할 필요가 있다.
- **셋째, 국방 AI와 핵심 인프라 보안에서 '선언' 대신 '감사 가능한 통제선'을 법·조달 기준에 박아야 한다.** 페이페이 리의 선회가 보여 주듯 국방 AI의 도입 여부 자체를 놓고 찬반을 다투는 단계는 이미 지났다. 한국 역시 국방 AI 도입을 추진하면서 "인간 감독을 유지한다"는 추상적 원칙 선언에 그치지 말고, 어떤 표적·지휘·사이버 작전에서 AI 자율 판단을 금지하고 로그·중단 스위치를 의무화할지, 그리고 병원·은행·전력망 등 국가 핵심 인프라 소프트웨어의 AI 기반 취약점 점검과 교체 예산을 어떻게 5년 단위 국정 과제로 묶을지 구체적 조달·감사 기준으로 명문화해야 한다.

## 확인하지 못한 것

- 파이낸셜타임스(FT)의 11월 29일자 코라이 카부크추오글루 인터뷰 원문([Financial Times](https://www.ft.com/content/f39caa56-dcac-4a01-83d2-64979e5709b1))은 유료 장벽으로 전체 문맥을 직접 열람하지 못했으며, FT 기사를 직접 인용·요약한 MLQ.ai와 OfficeChai의 11월 29일 보도 및 구글 공식 블로그를 교차 대조해 확인된 인용과 수치만 사용했다.
- 12월 5일 두 회사가 약점 발견 사실을 공식 확인했지만, 정확한 연구 방법과 시점은 2027년 1월 2일 현재까지도 비공개다. 30일 미국 정부의 전환 권고는 대상 암호 범주를 제시했을 뿐이다. 국정원이 연말 공개를 예고한 별도 「암호 키 관리 가이드라인」 역시 2027년 1월 2일 현재 공식 공개가 확인되지 않았다.
- Anthropic과 OpenAI가 최근 공개한 `VP ≠ VNP` 증명 및 행렬곱 지수 관련 린(Lean) 증명 코드는 자동 형식 검증은 통과했으나 인간 수학계의 정식 동료 심사(peer review)가 완료되지 않았으며, 본 기사에서 코드 원문을 직접 검증하지는 못했다.
- 한국 금융위원회가 12월 28일 금융권 PQC 전환 추진 방안(2027년 1월 협의체 구성·대형사 전환계획 금감원 제출 의무화)을, 과기정통부·KISA가 12월 9일 민간 전환 가이드 초안을 발표했으나, 국정원·금융당국이 미국·영국 AI 안전연구소와 비공개 사전 경보 채널을 운영 중인지에 대해서는 공식 입장을 확인하지 못했다.
- 본문 중 11월 마지막 주말의 세 사안을 '프런티어 연구소 자율 통제 모델의 구조적 파산'으로 연결한 분석, 딥마인드의 RSI 가속과 인간 감독 선언 사이의 구조적 긴장 평가, 페이페이 리의 발언을 민간 자율 윤리 시대의 종료로 해석한 대목, 그리고 한국의 PQC·사전 검증·국방 AI 감사 과제 제언은 확인된 1차 사실에 근거한 이 글의 해석과 판단이다.
- (갱신) 12월 1일 공개된 *The Builders* 8화 음성·영상 전체 녹취록은 직접 청취하지 못했으며, 정식 공개일(12월 1일)·분량(40분 2초)·실제 녹음일(2026년 3월 10일)은 애플 팟캐스트 공식 에피소드 메타데이터로 확인했다.

## 갱신 기록

- 2026-12-02: 월터 아이작슨 팟캐스트 페이페이 리 편(8화, 12월 1일) 정식 공개 및 실제 녹음일(2026년 3월 10일·AMD 합류 8개월 전) 확인 반영, 12월 1일 확인 일정 제거

- 2026-12-31: 미국 AI 연구소 12월 5일 공동 성명 및 미국 정부 30일 양자내성암호 전환 권고 확인. 연구 방법 공개와 국정원 키 관리 가이드라인 추적은 유지.
- 2027-01-02: 12월 28일 금융위원회 금융권 PQC 전환 추진 방안(2027년 1월 민·관 합동 협의체·가이드라인 마련, 대형사 전환계획 금감원 제출 의무화, 가상자산 상장 심사 양자 대응 반영) 및 12월 9일 과기정통부·KISA 민간 전환 가이드 초안 배포 반영. OpenAI·Anthropic 연구 방법 비공개 유지 및 국정원 암호 키 관리 가이드라인 연내 미공개 확인, 12월 31일 체크포인트를 2027년 3월 31일로 변경

## 출처

- [금융권 양자내성암호(PQC) 전환 간담회 개최 및 추진 방안 — 금융위원회 보도자료 (2026-12-28)](https://www.fsc.go.kr/no010101/88474)
- [2026년도 양자내성암호 전환 성과공유회 및 민간 전환 가이드 초안 배포 — 과기정통부·대한민국 정책브리핑 (2026-12-09)](https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792869)
- [민간 양자내성암호 전환 가이드 초안 안내 — 한국인터넷진흥원(KISA) (2026-12-09)](https://www.kisa.or.kr/2060305/form?postSeq=15&page=1)

- [Joint statement from Anthropic and OpenAI on recent advances in cryptography — Anthropic·OpenAI (2026-12-05)](https://www.anthropic.com/news/joint-statement-cryptography)
- [Joint Statement from ONCD, NSA, and CISA on Recent Advances in Cryptographic and Cybersecurity Capabilities — NSA (2026-12-02)](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/)
- [USG Follow-Up Joint Statement on Post Quantum Cryptography — NIST (2026-12-30)](https://www.nist.gov/news-events/news/2026/12/usg-follow-joint-statement-post-quantum-cryptography)
- [Fei-Fei Li Taught AI to See. Now She Wants It to Understand the World (The Builders, Ep. 8) — Apple Podcasts (2026-12-01)](https://podcasts.apple.com/us/podcast/fei-fei-li-taught-ai-to-see-now-she-wants-it-to-understand/id6820674378?i=1000805011504)
- [Fei-Fei Li says keeping AI out of warfare is not realistic — Crypto Briefing (2026-11-29)](https://cryptobriefing.com/fei-fei-li-ai-warfare-inevitable/)
- [Google DeepMind chief says recent leap in AI capabilities is fuelled by self-improvement — Financial Times (2026-11-29)](https://www.ft.com/content/f39caa56-dcac-4a01-83d2-64979e5709b1)
- [DeepMind's Kavukcuoglu credits self-improving AI for Google's Gemini run — MLQ.ai (2026-11-29)](https://mlq.ai/news/deepminds-kavukcuoglu-credits-self-improving-ai-for-googles-gemini-run/)
- [Google's Koray Kavukcuoglu Attributes Company's Recent AI Progress To RSI — OfficeChai (2026-11-29)](https://officechai.com/ai/googles-koray-kavukcuoglu-attributes-companys-recent-ai-progress-to-rsi/)
- [Introducing Gemini 4 Neon — Google 공식 블로그 (2026-11-18)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/)
- [AI labs sitting on 'bombshell' revelations that could cause global chaos, experts believe — The Guardian (2026-11-28)](https://www.theguardian.com/technology/2026/nov/28/ai-artificial-intelligence-encryption-global-chaos)
- [Could AI break encryption? What mathematical breakthroughs mean for cybersecurity — The Guardian (2026-11-28)](https://www.theguardian.com/technology/2026/nov/28/could-ai-break-encryption-what-mathematical-breakthroughs-mean-for-cybersecurity)
- [Every call — Scott Aaronson, Shtetl-Optimized (2026-11-27)](https://scottaaronson.blog/?p=10387)
- [HOLY SHIT HOLY SHIT HOLY SHIT HOLY SHIT — Scott Aaronson, Shtetl-Optimized (2026-11-25)](https://scottaaronson.blog/?p=10379)
- [I've been drinking wine in my kitchen — Scott Aaronson, Shtetl-Optimized (2026-11-24)](https://scottaaronson.blog/?p=10362)
- [Financial Stability Report - November 2026 — Bank of England (2026-11-26)](https://www.bankofengland.co.uk/financial-stability-report/2026/november-2026)
- [Bank of England Urges Firms to Move Faster on Quantum Security — The Quantum Insider (2026-11-27)](https://thequantuminsider.com/2026/11/27/bank-of-england-urges-firms-to-move-faster-on-quantum-security/)
- ['Godmother of AI' once said weaponizing AI went against her principles. Now she says war will use it — Fortune (2026-11-29)](https://fortune.com/2026/11/29/fei-fei-li-godmother-ai-war-inevitable-defend-peace-military/)
- [Bill Gates admits AI coding beats every human and wants the US to decide if open-source AI should even be allowed — Windows Latest (2026-11-28)](https://www.windowslatest.com/2026/11/28/better-than-any-human-being-microsoft-co-founder-bill-gates-admits-ai-coding-starting-with-claude-code-beats-every-human-and-wants-the-us-to-decide-if-open-source-ai-should-even-be-allowed/)
- [국정원, 양자내성암호 전환 지침 초안 공개…내년 상반기 확정 — 전자신문 (2026-11-16)](https://www.etnews.com/20261116000369)
- [리만 가설 증명했다는 클로드, 린(Lean)은 통과했지만 인간은 아직 이해하지 못했다 — Zeta4 Now 이전 기사 (2026-11-22)](https://now.zeta4.net/a/2026-11-22-riemann-hypothesis-claude-lean-correct-not-understood)

---

이 글은 공개 출처를 바탕으로 AI가 자동 생성한 초안을 검토해 발행했으며, 중요한 판단 전에는 연결된 원문을 확인해야 합니다.
