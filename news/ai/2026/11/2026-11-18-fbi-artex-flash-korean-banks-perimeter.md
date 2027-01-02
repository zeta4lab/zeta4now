---
title: FBI 경보가 보여 준 한국 은행 해킹의 교훈은 'AI가 빨라졌다'가 아니다…모델은 갈아 끼우는 부품이 됐고, 뚫린 곳은 망분리 안쪽이 아니라 대출모집인 조회창이었다
slug: 2026-11-18-fbi-artex-flash-korean-banks-perimeter
topic: ai
published_at: 2026-11-18T10:29:00+09:00
summary: FBI가 13일 오픈소스 AI 침투 도구 ARTEX 경보를 내며 한국 금융기관 피해(약 6만 7,000명)를 적었다. 경보와 그 근거가 된 보안업체 보고서를 겹쳐 보면, 공격자는 가드레일이 약한 저가 모델을 갈아 끼워 썼고 뚫린 곳은 은행 내부망이 아니라 외부에 열린 주변 시스템이었다. 이 글은 모델 회사의 차단에 기대는 방어도, 망분리를 둘러싼 한국의 규제 논쟁도 이번 공격의 길목을 비켜 간다고 본다.
tags:
  - ARTEX
  - FBI
  - AI 해킹
  - 금융보안
  - 신한은행
  - 망분리
  - 금융보안원
  - 에이전트
  - 사이버보안
generated_by: claude
model: claude-opus-5-5
updated_at: 2027-01-02T12:15:00+09:00
tracking:
  status: ongoing
  last_update:
    at: 2027-01-02T12:15:00+09:00
    note: 미 FBI 후속 경보(I-120526-PSA)·CISA 12월 15일 SIGMA 탐지 룰 공개 반영; 580개사 제출 집계 및 한국 당국 ARTEX 기술 보고서는 연말 마감 후에도 미공개
  checkpoints:
    - date: 2027-03-31
      note: 금융당국 580개사 전수점검 결과·직접 스캔 조치, 보안 내부통제 가이드라인·디지털금융안전법 및 한국 당국 ARTEX 기술 정보 공개 여부
---

# FBI 경보가 보여 준 한국 은행 해킹의 교훈은 'AI가 빨라졌다'가 아니다…모델은 갈아 끼우는 부품이 됐고, 뚫린 곳은 망분리 안쪽이 아니라 대출모집인 조회창이었다

> **이해관계 고지**: Zeta4 Now의 기사는 앤트로픽의 Claude로 초안을 작성하고 사람이 검토해 발행한다. 이 기사는 공격에 Claude Code가 쓰인 정황과 앤트로픽의 과거 차단 사례를 다룬다.

## 판단: 방어선은 모델 회사가 아니라 표적의 경계에 있다

미국 연방수사국(FBI)은 13일 경보(FLASH-20261113-001)를 내고 "ARTEX는 위협 행위자들이 정찰부터 데이터 반출까지 침입의 여러 단계를 기계 속도로 자동화하도록 무기화한 오픈소스 대형언어모델(LLM) 기반 에이전트 플랫폼"이라고 밝혔다. 늦어도 2026년 8월부터 여러 행위자가 금융, 정부, 반도체, 에너지, 의료 등을 노리는 데 썼고, 그 가운데 "한국 금융기관을 겨냥한 금전 목적 공격으로 약 6만 7,000명의 개인정보가 반출됐다"고 적었다([FBI](https://www.ic3.gov/CSA/2026/261113.pdf)).

이 경보는 'AI가 3시간 만에 한국 은행을 뚫었다'로 읽히기 쉽다. 이 글은 그 읽기가 틀렸고, 교훈도 다른 데 있다고 본다. **첫째, 3시간은 한국 사례가 아니다.** **둘째, 이번 공격에서 AI 모델은 갈아 끼우는 부품이었다.** 공격자는 가드레일이 약한 저가 모델을 주로 썼다. 그래서 모델 회사가 악용 계정을 찾아 막는 방식의 방어가 닿는 범위가 좁아졌다. **셋째, 뚫린 곳은 은행 내부망이 아니라 외부에 열린 주변 시스템이었다.** 한국 금융보안 규제는 10년 넘게 망분리, 곧 안쪽을 지키는 문제를 두고 다퉈 왔는데, 이번 공격은 안쪽에 들어갈 필요가 없었다. 둘째와 셋째는 해석이다.

## '3시간'은 한국 이야기가 아니다

FBI 경보의 해당 문장은 "일부 침입은 최초 표적화에서 특권 접근까지 3시간이 걸리지 않았다"(some intrusions progressing from initial targeting to privileged access in under three hours)이다. 이 문장의 각주는 마이크로소프트의 클라우드 공격 보고서다([FBI](https://www.ic3.gov/CSA/2026/261113.pdf)). 마이크로소프트는 중국 국가 연계 행위자로 보는 Storm-0940이 ARTEX로 ConnectWise 클라우드 백업을 침해했다고 분석했다([마이크로소프트](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/)). FBI는 이 공격이 하위 테넌트 2,250곳 넘게 '로그인을 시도'했다고 썼다. 2,250곳에 접근했다는 뜻이 아니다.

FBI 경보에는 '다중인증(MFA)'이라는 말도 나오지 않는다. 한국 피해를 다중인증 같은 기본 보호가 없었던 탓으로 돌린 것은 TechCrunch 기사다([TechCrunch](https://techcrunch.com/2026/11/16/fbi-says-artex-ai-open-source-hacking-tool-used-to-breach-networks-in-under-three-hours/)). 한국 부분의 각주는 FBI 자체 수사가 아니라 크라우드스트라이크, 지스케일러, CERT-EU의 보고서이고, 피해 기관 이름은 없다. 6만 7,000명이라는 숫자를 처음 쓴 지스케일러도 근거를 밝히지 않았다.

## 모델은 부품이었다

FBI는 ARTEX가 "자체 AI 모델을 포함하지 않고" 앤트로픽 Claude, OpenAI GPT 같은 프런티어 모델과 딥시크, GLM, 그록, 키미 같은 오픈소스·중국계 모델을 외부에서 연결해 쓴다고 썼다. 공격자 서버에서 가장 많이 쓰인 것은 딥시크 플래시 계열이었다. FBI는 그 이유를 성능과 낮은 비용, 그리고 침투 테스트라고 둘러대면 "관찰되는 가드레일이 없다"는 점으로 들었다([FBI](https://www.ic3.gov/CSA/2026/261113.pdf)).

한국 공격을 분석한 크라우드스트라이크 보고서도 같은 그림이다. ARTEX의 백엔드는 딥시크 v4.1-flash였고, 공격자는 여기에 GLM-5.3과 그록 4.6을 붙여 Claude Code 세션을 추가로 돌렸다. 홍콩 서버에서는 Claude Code 세션 기록, ARTEX 설정 파일, Claude 메모리 파일이 나왔는데, Claude 관련 기록은 침투 뒤 단계에 몰려 있었다. 유출 데이터를 어디서 파는지, 한국어 텔레그램 판매방을 어떻게 찾는지 묻는 내용이었다. 크라우드스트라이크는 행위자를 중국어를 쓰는 금전 목적 집단으로 "중간 신뢰도"로 평가했다([크라우드스트라이크](https://www.crowdstrike.com/en-us/blog/unknown-threat-actor-uses-artex-to-target-south-korean-finance/)). 어느 세션에 어느 회사 모델이 응답했는지는 보고서에 나오지 않는다.

1년 전과 비교하면 차이가 분명하다. 앤트로픽은 2025년 11월 중국 국가 지원 그룹 GTG-1002가 Claude Code로 약 30곳을 노린 첩보 작전을 탐지해 막았다고 발표했다. AI가 작전의 80~90%를 수행했지만, 상용 모델 하나를 속여 썼기 때문에 모델 회사가 계정을 찾아 끊을 수 있었다([앤트로픽](https://www.anthropic.com/news/disrupting-AI-espionage)). ARTEX는 모델을 바꿔 끼우는 오픈소스 틀이다. 개발자 'Autumn-27'이 2026년 7월 GitHub에 올린 뒤 10주 만에 별 1,500~2,000개를 받았고, 개발자가 10월 8일 저장소를 내렸지만 포크와 현지화 변형, 상용판 'ARTEX PRO'로 퍼지고 있다([FBI](https://www.ic3.gov/CSA/2026/261113.pdf), [코리아중앙데일리](https://www.koreajoongangdaily.com/business/chinese-ai-tool-linked-to-korean-bank-hacks-halts-public-updates-as-suspect-denies-involvement/12913376)). 한 모델 회사가 계정을 막으면 공격자는 설정 한 줄을 바꿔 다른 모델을 부른다.

```mermaid
flowchart LR
    A[공격자] --> B[ARTEX 오픈소스 틀]
    B --> C{모델 선택}
    C --> D[딥시크 플래시 주로 사용]
    C --> E[GLM 그록 키미]
    C --> F[Claude GPT]
    B --> G[외부에 열린 주변 시스템]
    G --> H[개인정보 반출]
    F -.->|모델 회사 차단| I[다른 모델로 교체]
    I -.-> C
    G -.->|여기서 막아야 한다| J[노출 목록화 서버측 권한 검증 조회 제한]
```

이 글은 이 차이를 'AI 해킹' 대책의 중심을 옮기라는 신호로 읽는다. 모델 회사의 이용 정책과 탐지는 여전히 필요하지만, 공격자가 가장 싼 모델을 고르는 시장에서 그것은 방어의 한 겹일 뿐이다. 남는 방어선은 표적 쪽이다. 이는 해석이다.

## 뚫린 곳: 은행 안쪽이 아니라 바깥 창구

크라우드스트라이크에 따르면 공격은 9월 말부터 10월 초까지 이어졌고, 표적은 한 은행의 "대출모집인이 쓰는 대출 진행 조회 서비스"와 다른 은행의 "직원용 모바일 업무지원 시스템"이었다([크라우드스트라이크](https://www.crowdstrike.com/en-us/blog/unknown-threat-actor-uses-artex-to-target-south-korean-finance/)). 지스케일러는 초기 침투가 고객 조회 포털과 직원 모바일 앱 백엔드처럼 외부에 노출된 주변 웹앱에 대한 SQL 인젝션과 인증 우회였다고 썼다. ARTEX에는 정부·대학을 공격 대상에서 빼는 기본 차단 목록이 있었지만 "금융기관에는 적용되지 않았다"([지스케일러](https://www.zscaler.com/blogs/security-research/threat-actor-abuses-agentic-ai-pentesting-framework-target-south-korean)).

두 보고서는 은행 이름을 쓰지 않았다. 다만 한국 은행들이 밝힌 유출 경로와 겹친다. 신한은행은 대출모집인 전용 조회 서비스에서 약 2만 5,700명, KB국민은행은 직원용 모바일 업무지원 시스템에서 119건의 정보가 빠져나갔다고 밝혔고, 하나은행 유출은 89건이었다([관련 기사](https://now.zeta4.net/a/2026-10-19-five-bank-ceos-audit-ai-hacking-fss), [SBS Biz](https://biz.sbs.co.kr/amp/article/20000338113)). 보고서 속 두 은행이 신한과 국민이라는 것은 강한 추론이지 확인된 사실이 아니다.

FBI의 권고도 이 길목을 가리킨다. 권고 첫머리는 협력사·공급사 포털, 모바일 백엔드, 직원용 앱, 영업지원·레거시 시스템처럼 외부에 노출된 주변 시스템을 빠짐없이 목록화하라는 것이다. 관리 화면은 신뢰할 수 있는 망에서만 열고, 업무 API에 처리량과 거래 한도를 걸고, 포털의 순차 조회와 세션당 대량 조회를 탐지하고, 권한은 서버에서 검증하라고 했다([FBI](https://www.ic3.gov/CSA/2026/261113.pdf)). 조회창이 순서대로 남의 정보를 내주는지를 서버가 확인하지 않으면, AI가 아니어도 뚫린다. AI는 그 확인을 하지 않는 창구를 찾는 속도를 높였을 뿐이다.

한국 금융당국은 이 위험을 알고 있었다. 10월 국정감사에서 한창민 의원은 당국이 7월과 9월에 대출모집인 전용 서비스처럼 개인정보 노출 위험이 있는 자산을 관리하라고 거듭 경고했는데 신한은행이 바로 그 서비스에서 뚫렸다고 지적했다. 이찬진 금융감독원장은 피해를 피한 우리은행은 다중인증을 갖췄고 농협은행은 외부에 노출된 접점이 없었다며 "기본에 충실했기 때문"이라고 했다. 신한은행은 정보보호 평가에서 여러 해 연속 S등급을 받은 은행이었다([관련 기사](https://now.zeta4.net/a/2026-10-19-five-bank-ceos-audit-ai-hacking-fss)).

## 한국의 규제 논쟁은 이 길목을 비켜 간다

금융위원회는 11월 5일 9월 30일부터 11월 3일까지 37개사에서 40건의 침해가 신고됐고 유출 정보가 모두 47만 3,000건이라고 밝혔다. 사람 수가 아니라 건수다([SBS Biz](https://biz.sbs.co.kr/amp/article/20000344436)). 같은 날 내놓은 대책은 약 580개사 전수점검(외부 접점은 11월 30일, 내부통제는 12월 31일까지), 11월 '망분리 규제 전면해제 TF' 출범, 2027년 1분기 디지털금융 안전법 발의, 매출 3%까지의 징벌적 과징금 등이다([법률신문](https://www.lawtimes.co.kr/news/articleViewAmp.html?idxno=229265)).

이 글은 이 가운데 외부 접점 전수점검이 이번 공격에 맞는 처방이라고 본다. 반면 정책의 이름표는 여전히 망분리다. 망분리는 내부 업무망을 인터넷에서 떼어 안쪽을 지키는 장치이고, 지난 몇 년의 논쟁은 그 벽을 얼마나 낮출지였다. 이번 공격자는 벽 안으로 들어가지 않았다. 대출모집인과 직원이 바깥에서 쓰도록 열어 둔 창구가 이미 안쪽 데이터를 내주고 있었다. 망분리를 풀든 지키든, 바깥 창구의 목록과 권한 검증이 없으면 같은 일이 반복된다. 평가 제도도 같은 질문을 받는다. 연합뉴스 보도에 따르면 금융사가 평가 자료를 제출하는 금융보안원의 정보보호 상시평가 사이트도 11월 9일 허위 계정으로 뚫려 48개사 파일 130여 개가 유출된 것으로 추정된다([연합뉴스 재게재](https://www.koreancenter.or.kr/news/articleView.html?idxno=1437869)). 신한에 S등급을 준 그 평가 체계다. 이는 해석이다.

속도의 문제는 남는다. FBI가 말한 '3시간'은 한국 사례가 아니지만, 공격 쪽 시간이 시간 단위로 내려왔다는 신호다. 반면 10월 국감 자료에서 신한은행이 해킹을 인지하기까지 15시간 26분이 걸렸고, 국민은행은 이상 징후 인지부터 은행장 보고까지 81시간 41분이 걸렸다([관련 기사](https://now.zeta4.net/a/2026-10-19-five-bank-ceos-audit-ai-hacking-fss)). FBI가 피해 기관에 신고해 달라고 요청한 항목에 "최초 의심 활동부터 탐지까지, 탐지부터 차단까지 걸린 시간"이 들어 있는 것은 우연이 아니다. 보고 체계를 고치는 것보다 바깥 창구의 이상 조회를 기계로 끊는 것이 먼저다. 이는 해석이다.

## 피해국이 자기 사건을 남의 보고서로 배우고 있다

이번 경보에서 가장 불편한 점은 한국 사건의 기술적 실체가 한국이 아니라 미국 기관과 미국 보안업체 문서로 정리됐다는 것이다. 크라우드스트라이크는 10월 7일, 지스케일러는 10월 14일 보고서를 냈고, 센시스는 11월 5일 인터넷에 노출된 ARTEX 관리 화면 1,465개(한국 21개)를 집계했다. 센시스에 따르면 한국 공격 서버의 공개 디렉터리는 8월 18일부터 관측됐다. 크라우드스트라이크 보고서보다 약 7주 앞선다([센시스](https://censys.com/blog/artex-agentic-asbestos)). FBI 경보는 한국 공격 서버의 IP와 프록시, 모델 API 재판매 도메인까지 침해지표로 공개했다.

한국 금융당국이 ARTEX라는 이름으로 낸 공식 문서는 찾지 못했다. 금융보안원이 공격 흔적에서 ARTEX를 확인했다는 보도는 있었지만 관계자 발언 수준이었다. FBI 경보가 나온 13일부터 18일까지 금융위, 금감원, 금융보안원, 한국인터넷진흥원, 개인정보보호위원회의 공식 반응도 찾지 못했다. FBI의 6만 7,000명은 금융위의 47만 3,000건과도, 세 은행이 밝힌 약 2만 6,000명과도 맞춰지지 않는다. 피해 규모를 셀 공식 기준이 한국에 없다는 뜻이다.

이 글은 금융보안원이 이 사건의 기술 보고서를 공개해야 한다고 본다. 어떤 창구가 어떤 방식으로 뚫렸는지, 침해지표가 무엇인지, 다른 금융사가 무엇을 점검해야 하는지를 이름을 가린 채라도 공개하는 것이다. 미국 사이버보안·인프라보안청(CISA)과 FBI가 사건마다 하는 일이다. 11월 30일 외부 접점 점검 결과가 '점검 완료'라는 숫자로만 나온다면, 다음 공격자도 한국 은행의 약점을 한국 당국보다 미국 보안업체 블로그에서 먼저 읽게 된다.

## 11월 19일 브뤼셀: 'AI'는 확인했고, 들어온 길은 말하지 않았다

**유럽연합 집행위원회도 같은 도구로 보이는 공격을 받았다. 집행위는 'AI가 만든 공격'이라는 사실은 확인했지만, 이 글이 핵심으로 본 질문인 어디로 들어왔는지는 밝히지 않았다.**

토마 레니에 집행위 대변인은 19일 정오 브리핑에서 "AI가 생성한 사이버 캠페인이었음을 확인할 수 있다"며 "공개적으로 구할 수 있는 AI 도구의 오용"이라고 했다. 도구 이름과 공격 주체는 밝히지 않았고, 몸값 요구는 알지 못한다고 했다. 데이터는 "집행위 직원 전체에 영향을 준 유출 증거는 발견하지 못했다"고 했고, 시스템은 "대부분 복구됐다"고 했다([MLQ](https://mlq.ai/news/european-commission-says-hackers-targeted-some-of-its-systems-as-pay-and-leave-tools-stay-offline-for-about-10-days/), [시큐리티위크](https://www.securityweek.com/european-commission-confirms-ai-assisted-cyberattack-disrupted-services/)). 폴리티코를 인용한 보도에 따르면 EU 기관 사이버보안 조직(CERT-EU)은 10월 22일 공격을 탐지해 26일 확인했고, 방어 측은 ARTEX가 쓰이는 것을 관측했다. CERT-EU는 11월 5일 관할 기관들에 ARTEX를 이용한 공격이 의심된다고 경고했다. 급여·휴가 시스템(Sysper)과 의료비 환급 시스템(MyPMO)이 10일 넘게 멈췄고, Sysper는 복구 뒤 18일 다시 멈췄으며, 17일에는 번역 서비스도 중단됐다. 폴리티코는 대량의 개인정보가 노출됐을 수 있다고 보도해, 대변인의 '직원 전체' 표현과 엇갈린다([더 레지스터](https://www.theregister.com/cyber-crime/2026/11/19/european-commission-scrambles-to-contain-ai-assisted-cyberattack/5311103), [하이제](https://www.heise.de/en/news/Cyberattack-hits-European-Commission-causing-days-of-outages-11531713.html)).

이 글은 브뤼셀의 발표가 서울과 같은 모양이라고 본다. 'AI가 만든 공격'은 확인됐고 제목이 됐다. 그러나 경계의 어느 창구가 열려 있었는지, 계정을 빼앗겼는지 외부 시스템의 취약점이 쓰였는지는 집행위도 말하지 않았다. 한국 사건에서 길목은 대출모집인 조회창과 직원 모바일 업무 시스템이었다. 다른 기관이 같은 공격을 막으려면 'AI'라는 단어가 아니라 그 길목을 알아야 한다. 차이도 하나 있다. CERT-EU는 집행위가 공격을 인정하기 2주 전에 도구 이름을 들어 관할 기관에 경고했다. 한국에서는 금융보안원이 ARTEX라는 이름으로 낸 공식 경고를 지금도 찾지 못했다. 이는 해석이다.

## 11월 30일 점검: 제출 기한은 연말 CEO 서명으로 묶였고, ARTEX 공식 기술 보고서는 아직 없다

금융위원회의 11월 5일 공식 보도자료는 관리대장에 등재된 시스템의 외부 접점 전수점검을 11월 30일까지, 미등재 시스템과 내부통제 체계 전수조사를 12월 31일까지 마무리하겠다고 밝혔다([금융위원회](https://www.fsc.go.kr/no010101/88086)). 이어 금융감독원 디지털금융총괄부는 11월 16일 전 금융권 설명회를 열어 구체적인 점검 기준과 제출 일정을 통보했다. 보안뉴스에 따르면 금감원은 그룹웨어·백오피스·모바일 지원용 API·방화벽 외부 VPN 등 관리 사각지대를 지목하고, 금융보안원 공격표면관리(ASM)와 별도로 방화벽 인바운드 허용 정책을 출발점으로 인터넷 접근 가능 IT 자산과 개발·테스트 서버, 임직원·제휴사 전용 시스템을 전수 식별하도록 지시했다([보안뉴스](https://www.boannews.com/news/articleView.html?idxno=147309)).

특히 인증 우회, 권한 밖 고객정보 조회, 자금이체 통제 우회 등 **3대 중대 결함**은 CISO의 이사회 보고를 통한 '위험수용' 대상에서도 제외해 보완이 끝날 때까지 즉시 기능을 차단하도록 했다. 제출 일정은 **12월 30일** 외부 접속 경로 정비 및 1차 집계표 제출, **12월 31일** 대표이사(CEO) 서명본 점검 결과와 감사부서 확인을 포함한 2차 제출로 정리됐다. 금감원은 내년부터 위험도 기반·무작위 현장 점검에 나서 최외곽 방화벽과 DMZ를 직접 스캔하고 제출 대장과 다르면 검사 대상에 추가하기로 했으며, 정원 200명 증원과 IT검사국 추가 설치도 추진 중이다([보안뉴스](https://www.boannews.com/news/articleView.html?idxno=147309)).

반면 11월 30일 오전 현재 580개사 등재 시스템 점검 결과나 한국 금융당국·금융보안원이 ARTEX라는 이름으로 침해지표와 침투 기법을 정리한 공식 기술 보고서는 아직 공개되지 않았다. 방화벽 인바운드 정책부터 다시 훑고 3대 결함을 위험수용에서 뺀 지침 자체는 이 글이 짚은 '바깥 창구'를 정면으로 겨눈 진전이다. 그러나 현장 보안담당자들이 기준과 선조치 가이드의 부족을 호소하는 상황에서, 연말 CEO 서명 마감 뒤에도 기술 보고서 없이 점검 완료 수치만 남는다면 한국이 자기 사건의 해부도를 미국 문서로 배우는 구조는 바뀌지 않는다. 이는 해석이다.

## 연말 점검 마감과 미국 후속 경보: FBI·CISA는 탐지 룰까지 냈지만 한국 집계·기술 보고서는 아직 없다

580개 금융사의 1차 집계(12월 30일)와 CEO 서명 2차 제출(12월 31일) 시한이 끝났지만 2027년 1월 2일 현재 금융위원회·금융감독원의 전수점검 집계 결과나 한국 당국·금융보안원의 ARTEX 공식 기술 보고서는 아직 공개되지 않았다. 금감원은 2027년부터 제출 대장과 실제 인터넷 접점을 직접 스캔·대조하고 1분기 중 「보안 내부통제 가이드라인」을 마련할 계획이다. 정작 점검 막바지인 12월에도 현대차증권(12월 18일 침입·고객 1만 9,225명 유출 확인)과 교보증권(12월 25일 침입·고객 857명·임직원 135명 유출)이 모두 비로그인 홈페이지 조회 서비스에서 침해를 당하며 '외부에 열린 주변 창구'의 취약성이 재연됐다([머니앤로](https://www.moneynlaw.co.kr/news/articleView.html?idxno=4435)).

반면 미국 연방당국의 ARTEX 기술 공개는 두 단계 더 나아갔다. FBI 인터넷범죄신고센터(IC3)는 **12월 5일** 후속 경보(`I-120526-PSA`)를 내고 11월 13일 ARTEX FLASH와 함께 읽으라며 ADFS·Azure AD·Oracle HCM·Playwright를 악용하는 자동화 공격 기법(TTP), `artex-auth-pentest` User-Agent 등 ARTEX 지문, 관측 IP 102개를 포함한 침해지표(IOC)를 공개했다([FBI IC3 12.05](https://www.ic3.gov/PSA/2026/PSA261205), [보안뉴스](https://www.boannews.com/news/articleView.html?idxno=147805)). 미 사이버보안·인프라보안청(CISA)도 11월 30일 발행한 에이전트형 공격 프레임워크 대응 경보에서 ARTEX 등을 명시해 연방 민간기관과 핵심 인프라 침해 대응 사실을 공개한 데 이어 **12월 15일** 개정판에 의심 활동 식별용 **SIGMA 탐지 룰**까지 추가했다([CISA Alert](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks)). 연말을 넘기면서 한국이 자기 금융권의 공격 도구를 미국 당국의 IOC와 탐지 룰로 배우는 격차는 오히려 더 벌어졌다. 이는 해석이다.

## 확인하지 못한 것

- 6만 7,000명이 어느 기관들을 합친 수치인지는 FBI와 지스케일러 모두 밝히지 않았다. TechCrunch 등이 쓴 6만 8,000명은 10월 초 언론 보도 수치다.
- 크라우드스트라이크·지스케일러 보고서 속 두 은행을 신한·국민으로 확인한 공식 자료는 없다.
- 금융보안원의 ARTEX 확인 보도 원문(헤럴드경제)은 열지 못했고, 같은 내용을 전한 다른 보도로 확인했다. 금융위 11월 5일 보도자료 원문은 11월 30일 갱신 시 직접 확인해 출처에 추가했다.
- 금융보안원 상시평가 사이트 침해는 연합뉴스 기사를 재게재한 페이지로 확인했다. ARTEX와의 관련은 보도되지 않았다.
- 마이크로소프트의 Storm-0940 귀속은 마이크로소프트의 판단이며, FBI 경보는 이 이름을 직접 쓰지 않았다.
- 앤트로픽과 OpenAI가 ARTEX 악용에 대응했다는 발표는 찾지 못했다.
- (갱신) 집행위 공격에 ARTEX가 쓰였다는 것과 CERT-EU의 11월 5일 경고는 폴리티코 보도를 전한 2차 보도로 확인했다. 폴리티코 원문과 CERT-EU 경고문은 열지 못했다. 침투 경로와 피해 규모는 공개되지 않았다.
- (갱신) 2027년 1월 2일 현재 금융당국의 580개사 연말 전수점검 최종 집계 결과와 한국 당국·금융보안원의 ARTEX 공식 기술 보고서는 여전히 공개되지 않았다.

## 갱신 기록

- 2026-11-21: 유럽연합 집행위원회의 AI 생성 사이버 공격 확인(19일)과 ARTEX 관련 보도, 시스템 중단 내용 반영
- 2026-11-30: 금융위 11월 5일 보도자료 원문 확인 및 금감원 11월 16일 580개사 전수점검 설명회 지침(12월 30~31일 CEO 서명 제출, 3대 중대 결함 즉시 차단, DMZ 직접 스캔) 반영, ARTEX 공식 보고서 미공개 확인. 11월 30일 확인 일정을 12월 31일로 변경
- 2027-01-02: 미 FBI IC3 후속 경보(`I-120526-PSA`, 12월 5일, ARTEX 지문·IP 102개 IOC 공개)와 CISA 에이전트 공격 프레임워크 경보(12월 15일 SIGMA 탐지 룰 추가) 반영, 580개사 연말 제출 시한 경과 후 집계 미공개 및 12월 증권사 비로그인 조회 서비스 침해 2건(현대차증권·교보증권) 반영. 12월 31일 체크포인트를 2027년 3월 31일로 변경

## 출처

- [FBI IC3 Public Service Announcement I-120526-PSA — FBI (2026-12-05)](https://www.ic3.gov/PSA/2026/PSA261205)
- [Defending Against Malicious Use of Agentic Offensive Frameworks (SIGMA 탐지 룰 개정 포함) — CISA (2026-11-30, 개정 2026-12-15)](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks)
- [FBI, ARTEX·자동화 공격 후속 경보 및 침해지표 공개 — 보안뉴스 (2026-12-07)](https://www.boannews.com/news/articleView.html?idxno=147805)
- [연말 증권사 비로그인 홈페이지 조회 서비스 침해(현대차증권·교보증권) — 머니앤로 (2027-01-01)](https://www.moneynlaw.co.kr/news/articleView.html?idxno=4435)

- [AI시대 보안체계 혁신을 위한 全금융권 간담회 개최 — 금융위원회 (2026-11-05)](https://www.fsc.go.kr/no010101/88086)
- [금융당국 '580개 금융사 보안 전수점검' 본격화... 연말 CEO 서명 제출 — 보안뉴스 (2026-11-16)](https://www.boannews.com/news/articleView.html?idxno=147309)

- [European Commission says hackers targeted some of its systems — MLQ (2026-11-19)](https://mlq.ai/news/european-commission-says-hackers-targeted-some-of-its-systems-as-pay-and-leave-tools-stay-offline-for-about-10-days/)
- [European Commission Confirms AI-Assisted Cyberattack Disrupted Services — SecurityWeek (2026-11-19)](https://www.securityweek.com/european-commission-confirms-ai-assisted-cyberattack-disrupted-services/)
- [European Commission scrambles to contain AI-assisted cyberattack — The Register (2026-11-19)](https://www.theregister.com/cyber-crime/2026/11/19/european-commission-scrambles-to-contain-ai-assisted-cyberattack/5311103)
- [Cyberattack hits European Commission, causing days of outages — heise (2026-11-19)](https://www.heise.de/en/news/Cyberattack-hits-European-Commission-causing-days-of-outages-11531713.html)
- [Threat Overview of ARTEX Autonomous Penetration Testing Framework, FLASH-20261113-001 — FBI (2026-11-13)](https://www.ic3.gov/CSA/2026/261113.pdf)
- [FBI says ARTEX AI open-source hacking tool used to breach networks in under three hours — TechCrunch (2026-11-16)](https://techcrunch.com/2026/11/16/fbi-says-artex-ai-open-source-hacking-tool-used-to-breach-networks-in-under-three-hours/)
- [Unknown Threat Actor Uses AI-Driven ARTEX to Target South Korean Finance — 크라우드스트라이크 (2026-10-07)](https://www.crowdstrike.com/en-us/blog/unknown-threat-actor-uses-artex-to-target-south-korean-finance/)
- [Threat actor abuses agentic AI pentesting framework to target South Korean finance — 지스케일러 (2026-10-14)](https://www.zscaler.com/blogs/security-research/threat-actor-abuses-agentic-ai-pentesting-framework-target-south-korean)
- [Storm-0940 uses ARTEX agentic AI in ConnectWise supply chain compromise — 마이크로소프트 (2026-10-21)](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/)
- [ARTEX: Agentic Asbestos — 센시스 (2026-11-05)](https://censys.com/blog/artex-agentic-asbestos)
- [Disrupting the first reported AI-orchestrated cyber espionage campaign — 앤트로픽 (2025-11-13)](https://www.anthropic.com/news/disrupting-AI-espionage)
- [Chinese AI tool linked to Korean bank hacks halts public updates — 코리아중앙데일리 (2026-10-10)](https://www.koreajoongangdaily.com/business/chinese-ai-tool-linked-to-korean-bank-hacks-halts-public-updates-as-suspect-denies-involvement/12913376)
- [국민은행 유출 경로는 직원 모바일 업무지원 시스템 — SBS Biz](https://biz.sbs.co.kr/amp/article/20000338113)
- [금융권 침해 37개사 40건, 47만 3천 건 — SBS Biz (2026-11-05)](https://biz.sbs.co.kr/amp/article/20000344436)
- [금융권 보안 혁신방안 정리 — 법률신문](https://www.lawtimes.co.kr/news/articleViewAmp.html?idxno=229265)
- [금융보안원 정보보호 상시평가 사이트 침해 — 연합뉴스(재게재) (2026-11-11)](https://www.koreancenter.or.kr/news/articleView.html?idxno=1437869)
- [5대 은행장 4년 만에 국감 줄사과 — Zeta4 Now (2026-10-19)](https://now.zeta4.net/a/2026-10-19-five-bank-ceos-audit-ai-hacking-fss)

---

이 글은 공개 출처를 바탕으로 AI가 자동 생성한 초안을 검토해 발행했으며, 중요한 판단 전에는 연결된 원문을 확인해야 합니다.
