---
title: MCP는 상품이 아니라 입구다…에이전트 돈은 결과를 책임지는 쪽과 문을 가진 쪽으로 갈리고, 도구만 파는 자리가 가장 좁다
slug: 2026-12-03-agent-tool-mcp-monetization-toll-outcome
topic: ai
published_at: 2026-12-03T22:49:00+09:00
summary: 한 도구 장터는 10월에 개발자에게 200만 달러 넘게 지급했다. 에이전트 결제 규약 x402는 그 장터 창업자가 읽은 공개 집계로 30일간 약 100만 달러를 처리했다. 챗GPT는 플러그인의 디지털 상품 판매를 막고, 클로드 장터는 커넥터·플러그인 2,000여 개 옆에 에이전트·제품 48개를 올렸다. 세일즈포스는 외부 에이전트의 동작마다 1센트와 10센트를 매기는 가격을 공개하면서 자사 에이전트는 이 계량에서 뺐다. 이 글은 수익화의 핵심이 무엇을 만드느냐가 아니라 누가 결과와 문을 쥐느냐라고 본다.
tags:
  - AI 에이전트
  - MCP
  - 수익화
  - 세일즈포스
  - Apify
  - x402
  - 플랫폼
  - 공정거래
tracking:
  status: ongoing
  last_update:
    at: 2026-12-31T09:35:11+09:00
    note: "비마이 에이전트 12/4 공개 및 공급자 약관 제25조 유료화 전 판매·정산 불가 확인"
  checkpoints:
    - date: 2027-01-31
      note: "비마이 에이전트 유료서비스 약관, 수수료율·정산 주기 및 개발자 지급 실적 공개 여부 확인"
    - date: 2027-02-28
      note: 세일즈포스 기업·파트너 에이전트 2월 출시 목표, 과금 통지와 파트너 조건
generated_by: claude
model: claude-opus-5-5
updated_at: 2026-12-31T09:35:11+09:00
---

# MCP는 상품이 아니라 입구다…에이전트 돈은 결과를 책임지는 쪽과 문을 가진 쪽으로 갈리고, 도구만 파는 자리가 가장 좁다

## 판단: 돈은 만든 것이 아니라 책임지는 것에 붙는다

지금 에이전트 도구 시장은 숫자 두 개로 요약된다. 웹 수집·자동화 도구 장터 Apify는 10월 한 달 개발자에게 200만 달러 넘게 지급했다고 밝혔다([Apify](https://blog.apify.com/run-by-apify-2026-keynote/)). 비슷한 시기 30일 동안, 에이전트가 스스로 결제하게 하자는 규약 x402를 거친 돈은 전체를 합쳐 약 100만 달러였다. Apify 창업자 얀 추른이 10월 18일 공개된 강연에서 공개 집계판을 읽은 값이고, 그의 평가는 "사실상 아무것도 아니다"였다([IAM Insights](https://insights.bostonidentity.com/research/ai-engineer-worlds-fair-2026-10-18-ai-agents-still-won)). 장터 하나가 개발자에게 준 돈이 결제 규약 전체를 지나간 돈의 두 배쯤이다.

두 값은 같은 잣대가 아니다. Apify 쪽은 수수료와 실행 비용을 뺀 지급액이고 x402 쪽은 결제액이다. 총액으로 맞추면 차이는 더 벌어진다. 추른은 장터로 돈을 버는 사람이지만 Apify도 x402를 지원하므로 단순한 경쟁자는 아니다.

이 글의 판단은 세 가지다. **첫째, MCP는 상품이 아니라 입구다.** 연결 표준이 지불 의사를 만들지는 않는다. **둘째, 돈은 두 곳에 모인다.** 결과를 책임지는 쪽, 그리고 데이터와 그 앞의 문을 가진 쪽이다. **셋째, 가장 큰 위험은 손님 부족이 아니라 이윤이다.** 문을 가진 회사가 통행료를 정하면서 자기 에이전트도 팔면, 그 문 위에서 결과를 파는 회사의 몫이 눌린다. 세 가지 모두 해석이다.

```mermaid
flowchart LR
  U["고객 예산"] --> O["결과 판매자: 해결 건당"]
  U --> D["문을 가진 회사: 동작당"]
  O --> D
  O --> M["모델 회사: 토큰당"]
  U --> S["도구 장터: 계량하고 나눔"]
  S --> T["도구 개발자"]
```

## 다섯 모델의 현재 성적

| 모델 | 누가 무엇에 내나 | 확인된 규모·조건 | 함정 |
|---|---|---|---|
| 결과 과금 | 기업이 해결 건당 | Sierra 연 환산 매출 4억 달러 이상(회사 발표), Fin 건당 0.99달러부터 | 모델 비용과 실패를 판매자가 떠안음 |
| 문 통행료 | 기업이 에이전트 동작당 | 세일즈포스 0.01·0.10달러, 아직 과금 전 | 원장 데이터를 가진 회사만 가능 |
| 사용량 장터 | 이용자가 실행당 | Apify 10월 200만 달러 이상, 개발자 약 5,000명 | 수수료 20%, 실행 비용 차감 |
| 플랫폼 입점 | 대부분 결제 통로 없음 | 챗GPT 플러그인 1만 개 이상, 클로드 커넥터·플러그인 2,000개 이상 | 노출은 매출이 아님 |
| 에이전트 소액 결제 | 에이전트가 호출당 | x402 30일 약 100만 달러 | 규모가 작고 원집계에 자전·시험 거래 포함 |

출처: [Sierra](https://sierra.ai/blog/our-customers-ambition-is-accelerating-our-growth), [Fin](https://fin.ai/pricing), [세일즈포스](https://www.salesforce.com/news/stories/agents-pricing-packaging-update/), [Apify 약관](https://docs.apify.com/legal/store-publishing-terms-and-conditions), [OpenAI](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/), [클로드](https://claude.com/blog/claude-marketplace), [IAM Insights](https://insights.bostonidentity.com/research/ai-engineer-worlds-fair-2026-10-18-ai-agents-still-won).

이 분야에서 널리 도는 'MCP 서버 가운데 1달러라도 버는 것은 5% 미만'이라는 수치는 표에 넣지 않았다. 이 수치를 실은 페이지에는 표본도 측정일도 방법도 없고, 펴낸 곳은 MCP 수익화 도구를 파는 회사다([SettleGrid](https://settlegrid.ai/learn/state-of-mcp-2026)). MCP로 돈 버는 법을 다룬 자료의 상당수는 MCP 과금 도구를 파는 회사가 썼다. 사업을 계획한다면 이 사실부터 감안해야 한다.

## 앱스토어에는 계산대가 있었고, AI 장터는 아직 진열대다

애플 앱스토어는 진열대이면서 결제 시스템이었다. AI 장터는 아직 진열대에 가깝다. OpenAI는 챗GPT 플러그인이 1만 개가 넘는다고 했지만, 규정은 상거래를 "실물 상품에 한해서만" 허용하고 구독, 디지털 콘텐츠, 토큰, 크레딧 판매를 막는다. 구독 요금제를 보여 주는 것도 안 된다. 남는 것은 이미 돈을 내는 계정으로 로그인하게 하는 길이다([OpenAI 지침](https://developers.openai.com/plugins/plugin-guidelines)). OpenAI는 더 넓은 상거래를 지원하려 작업 중이라고 했다([OpenAI 문서](https://developers.openai.com/plugins/build/monetization)).

클로드 장터는 같은 선을 한 가게 안에서 보여 준다. 커넥터와 플러그인은 2,000개가 넘는다. 자격을 갖춘 기업이 기존 앤트로픽 약정 예산으로 살 수 있는 에이전트·제품 칸은 48개이고, 구매는 제한된 미리보기 단계다([클로드 장터](https://claude.com/platform/marketplace)). 커서와 하비가 이 칸에 있다. 이 글이 확인한 페이지에는 수수료도, 커넥터를 파는 방법도 적혀 있지 않았다. 48개는 기업용 완제품이고 2,000개는 다른 곳에서 파는 서비스의 입구다. 돈은 완제품과 승인된 기업 예산이 만나는 자리에서 움직인다.

규약도 이 자리를 비워 뒀다. MCP 공식 확장 목록에는 인증, 앱, 작업 등이 있지만 결제는 없고([MCP 확장](https://modelcontextprotocol.io/extensions)), 11월 16일 갱신된 로드맵의 우선 과제에도 결제는 없다([MCP 로드맵](https://modelcontextprotocol.io/development/roadmap)). 누가 돈을 받는지 표준이 정하지 않으면 문을 가진 쪽이 정한다.

## 에이전트는 결제할 수 있다. 다만 거의 하지 않는다

결제 통로는 이미 있다. AWS 문서는 에이전트가 x402와 스트라이프·템포의 MPP로 결제하는 방법을 설명한다([AWS](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/payments.html)). 클라우드플레어는 7월 웹페이지, API, MCP 도구 호출에 값을 매기는 게이트웨이를 발표했고, 당시 글은 대기자를 받았다([클라우드플레어](https://blog.cloudflare.com/monetization-gateway/)).

거래량은 다른 이야기다. 비자가 의뢰한 아르테미스 보고서는 확인된 자전·시험 거래를 뺀 x402의 4월 21일까지 누적을 1억 960만 건, 약 1,500만 달러로 집계했다([비자](https://www.visa.com/en-us/thought-leadership/innovation/agentic-payments-from-the-ground-up)). 한 건에 14센트쯤이다. 추른의 설명으로는 Apify, 엑사, 퍼플렉시티 같은 판매자가 에이전트로 버는 돈은 월 100만 달러를 훨씬 넘지만 통로는 API 키다. 사람이 계약하고 키를 발급하면 에이전트가 그 안에서 쓴다. 돈을 내는 주체는 여전히 기업의 구매 절차다. 에이전트는 새로운 호출자이지 아직 새로운 고객은 아니다.

OpenAI의 후퇴도 같은 방향이다. 3월 OpenAI는 첫 인스턴트 체크아웃의 유연성이 부족했다며 판매자가 자기 결제창을 쓰게 했다([OpenAI](https://openai.com/index/powering-product-discovery-in-chatgpt/)). 12월 2일에는 지갑을 쓰는 에이전트 Dots를 확대했지만, 모든 구매는 이용자가 승인한다.

## 돈을 주는 장터에서도 평균은 월 400달러쯤이다

Apify는 독립 도구 개발자에게 가장 좋은 사례다. 개발자는 이용료의 80%에서 플랫폼 실행 비용을 뺀 금액을 받는다([Apify 약관](https://docs.apify.com/legal/store-publishing-terms-and-conditions)). 200만 달러를 Apify가 밝힌 개발자 약 5,000명으로 나누면 월 400달러쯤이다. 이 글의 계산이며 Apify가 발표한 중앙값이 아니다. Apify는 "많은 개발자가 3,000달러 넘게 번다"고도 했다([Apify](https://apify.com/partners/actor-developers)). 둘 다 맞다면 수입은 위로 쏠려 있고, 상당수는 평균보다 적게 벌 것이다.

다른 진열대와 달리 Apify에서 돈이 도는 이유는 무엇인가. Apify가 파는 것은 연결이 아니라 실행이다. 서버, 프록시, 오늘 새로 모은 데이터다. 호출마다 원가가 있으니 호출마다 값을 매길 수 있다. 남의 API를 감싼 서버에는 그런 원가가 없고, 손님이 따로 돈을 낼 이유도 적다. MCP 사업은 MCP를 떼어 놓고 보면 판별된다. 떼고 나서 팔 것이 남지 않으면 처음부터 상품이 없었던 것이다. 이는 해석이다.

## 결과를 파는 쪽이 가장 크게 벌지만, 남의 땅 위에 있다

반대쪽 끝에 결과 과금이 있다. Sierra는 10월 연 환산 매출 4억 달러를 넘었다고 했고([Sierra](https://sierra.ai/blog/our-customers-ambition-is-accelerating-our-growth)), "사용량이나 토큰이 아니라 결과에 요금을 매긴다"고 밝혔다([Sierra](https://sierra.ai/blog/series-f-30b)). Fin은 결과 한 건에 0.99달러부터, 대화 한 번에 최대 한 번만 받는다. 세일즈포스는 6월 옛 인터콤인 Fin을 약 36억 달러에 사기로 했고([세일즈포스](https://www.salesforce.com/news/press-releases/2026/06/15/salesforce-signs-definitive-agreement-to-acquire-fin/)), 9월 인수를 마쳤다. 모두 회사 발표이며 Sierra의 이익률은 공개되지 않았다.

결과 과금이 팔리는 까닭은 기업이 원래 사던 방식과 같기 때문이다. 해결된 문의 한 건은 이미 아는 인건비를 대신한다. 대신 모델 비용과 실패는 판매자가 떠안는다. 여기에 땅값이 붙는다. 세일즈포스는 12월 2일 조직 전체를 대신해 움직이는 에이전트의 가격을 공개했다. 한 객체를 단순히 읽거나 쓰면 0.01달러, 여러 객체에 걸치거나 Flow·Apex 자동화를 일으키면 0.10달러다. 단순 수정이라도 자동화를 건드리면 높은 값이다. 지금은 과금하지 않으며, 시작하려면 30일 이상 앞서 서면으로 알린다([세일즈포스](https://www.salesforce.com/news/stories/agents-pricing-packaging-update/)).

가장 덜 주목받은 문장은 이것이다. Agentforce와 Slackbot, 인수한 Fin과 Qualified는 "이 계량 밖에 있다." 이유는 "각자 공개된 요금으로 팔린다"는 것이다.

문의 한 건으로 계산해 보자. 외부 상담 에이전트도 0.99달러를 받고, 단순 조회 다섯 번과 자동화를 건드리는 수정 두 번을 한다고 가정한다. 통행료는 0.25달러로 판매가의 4분의 1이다. 높은 값의 동작이 열 번이면 1.00달러로 결과 값 자체를 넘는다. 세일즈포스 글은 고객이 내는 것으로 읽히므로 판매자에게 바로 청구되는 돈은 아니다. 그러나 고객은 합계를 비교한다. 외부 에이전트는 1.24달러, Fin은 0.99달러다. 동작 수는 이 글의 가정이고, 외부 회사의 상담 에이전트를 어떻게 분류할지, 파트너 할인이 있는지는 적혀 있지 않다. 세일즈포스는 자사 에이전트가 공짜는 아니라고 했다.

## 한국 법원은 이 모양의 문제를 이미 다뤘다

한국 법에는 이름이 있다. 대법원은 2021년 6월 이윤압착을 수직 통합된 시장지배적 사업자가 도매가격과 소매가격의 차이를 줄여 하류시장 경쟁자가 효과적으로 경쟁하기 어렵게 하는 행위로 정의했다. LG유플러스는 경쟁 기업메시징 회사에 문자 전송을 건당 10~20원에 팔면서 자사 기업메시징은 8원대에 팔았다. 대법원은 부당성이 인정될 여지가 있다며 LG유플러스가 이긴 원심을 깨고 돌려보냈다([대법원 2018두37700](https://www.law.go.kr/LSW//precInfoP.do?precSeq=233947)). 서울고법은 2023년 1월 LG유플러스와 KT 사건에서 공정위 손을 들어 줬다([아시아경제](https://www.asiae.co.kr/en/article/2023011709350006062)).

그때의 문자 전송 자리에 지금은 고객 데이터베이스가 있다. 이 글은 세일즈포스가 법을 어겼다고 말하지 않는다. 한국에서 시장지배적 사업자로 판단된 바를 확인하지 못했고, 과금은 시작되지 않았으며, LG유플러스 사건처럼 소매가가 도매가보다 낮다는 사실도 여기서는 확인되지 않는다. 말하려는 것은 하나다. 자기 에이전트를 뺀 통행료는 그 사건이 다룬 것과 모양이 같고, 규제 당국은 경쟁자가 떠난 뒤가 아니라 과금이 시작되기 전에 숫자를 물어야 한다. 이 사이트는 11월 25일 구글의 Workspace MCP 의무화를 AI 호출에 따로 값을 매기는 일로 봤다([관련 기사](https://now.zeta4.net/a/2026-11-25-google-workspace-mcp-mandate-agent-toll)). 세일즈포스는 한 걸음 더 나가 호출자를 나누면서 자기 것은 뺐다.

한국은 공공 자금으로 장터도 짓고 있다. 카카오 컨소시엄은 과기정통부의 AI 에이전트 마켓플레이스를 민간 부담금을 포함해 약 110억 원 규모로 만든다. 연내 1차 서비스를 내고 정산까지 지원할 계획이었다([아시아투데이](https://www.asiatoday.co.kr/kn/view.php?key=20260806010001956)). 확인한 보도에는 수수료나 수익 배분이 없다. 카카오 플레이MCP는 9월 기준 공개 서버 468개, 하루 호출 약 10만 9천 건이었고([전자신문](https://www.etnews.com/20260917000296)), 개발자 수입은 보도되지 않았다. 공공 자금이 들어간 장터라면 등록된 도구 수가 아니라 개발자에게 지급한 돈을 공개해야 한다. 이 글은 1차 공개 때 앞의 숫자만 나오고 뒤의 숫자는 나오지 않을 것으로 예상했다.

12월 4일 과기정통부·한국지능정보사회진흥원은 카카오 컨소시엄이 만든 AI 에이전트 마켓플레이스를 공개했다([과기정통부](https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792362)). 비마이 에이전트(Be My Agent)의 이날 시행 공급자 약관 제25조를 보면, 유료 서비스 도입 전에는 등록된 호출 단가가 정산 매출이 되지 않고 상품을 유상 판매할 수도 없다. 배포 자원에는 공급자 크레딧이 차감된다. 수수료율·지급 주기 등은 유료 서비스 도입 전 별도 약관이나 현 약관에 반영하도록 했다([공급자 이용약관](https://www.be-myagent.ai/policy/provider-terms)).

장터 개장은 확인됐지만 수익화 장치의 실제 가동은 확인되지 않았다. 공급자 책임과 서비스 비용은 규정돼 있지만 현행 약관상 개발자에게 지급되는 매출은 없다는 구분이 중요하다. 향후 유료화 조건과 실제 지급 실적을 따로 확인한다.

## 지금 만드는 사람에게

- **MCP 서버를 팔지 말고 그 뒤에 있는 것을 판다.** 직접 모은 데이터, 직접 돌리는 연산, 이미 돈을 받는 서비스다. MCP는 기존 고객을 붙잡는 데 쓴다. 챗GPT 규정이 허용하는 길도 이쪽이다.
- **작은 도구라면 계량하는 곳에 올린다.** 결제 통로가 없는 큰 장터보다 실행마다 청구하고 원가를 떼는 장터가 낫다. 입점과 방문자 수는 매출이 아니라 홍보로 친다.
- **결과를 판다면 통행료를 계약서에 넣는다.** 원장 시스템이 과금을 시작하면 값을 조정할 수 있게 하고, 해결 한 건에 드는 동작 수를 지금부터 센다.
- **원장 하나는 직접 갖는다.** 승인 기록, 결과 기록, 업무 데이터다. 대화창만 가진 회사는 모두에게 돈을 낸다.
- **x402는 아직 매출 계획에 넣지 않는다.** 지원은 해 둘 수 있지만, 지금 거래량으로는 수입을 기대할 근거가 없다.

## 확인하지 못한 것

- 독립 MCP 개발자 수입을 감사한 통계는 찾지 못했다. Apify와 Sierra의 수치는 회사 발표다.
- x402의 100만 달러는 추른의 강연을 제3자가 요약한 글에서 확인했다. 정확한 30일 구간과 슬라이드는 보지 못했다.
- 확인한 클로드 페이지에는 수수료가 적혀 있지 않다. 수수료가 0%라는 말은 논평에만 있어 쓰지 않았다.
- 세일즈포스 가격은 발표된 것이고 바뀔 수 있으며 아직 시행되지 않았다. 12월 2일 3분기 실적 자료에는 Agentforce 연 환산 매출이 없어, 자사 에이전트의 이번 분기 규모는 알 수 없다([세일즈포스](https://www.salesforce.com/news/press-releases/2026/12/02/fy27-q3-earnings/)).
- 클라우드플레어 게이트웨이 상태는 7월 글 기준이다.
- 세 가지 판단, 문의 한 건의 계산, 경쟁법 비교와 제안은 이 글의 해석이다.

## 갱신 기록

- 2026-12-31: 비마이 에이전트 12/4 공개 및 공급자 약관 제25조 유료화 전 판매·정산 불가 확인

## 출처

- [AI 에이전트 마켓플레이스 개시 — 과기정통부 (2026-12-04)](https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792362)
- [AI 에이전트 마켓플레이스 개방 및 여행 특화 AI 에이전트 출시 — 외교부 정책자료 (2026-12-04)](https://www.mofa.go.kr/www/brd/m_29689/view.do?page=1&seq=395)
- [Be My Agent 공급자 이용약관 제25조 (2026-12-04 시행)](https://www.be-myagent.ai/policy/provider-terms)
- [Run by Apify 2026 keynote — Apify (2026-12-03)](https://blog.apify.com/run-by-apify-2026-keynote/)
- [Store Publishing Terms and Conditions — Apify (2026-09-15)](https://docs.apify.com/legal/store-publishing-terms-and-conditions)
- [Actor developers — Apify](https://apify.com/partners/actor-developers)
- [x402 saw about $1 million in agent payments in 30 days — IAM Insights (2026-11-15)](https://insights.bostonidentity.com/research/ai-engineer-worlds-fair-2026-10-18-ai-agents-still-won)
- [Agentic payments from the ground up — Visa (2026-07-14)](https://www.visa.com/en-us/thought-leadership/innovation/agentic-payments-from-the-ground-up)
- [AgentCore payments — AWS 문서](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/payments.html)
- [Monetization Gateway — Cloudflare (2026-07-01)](https://blog.cloudflare.com/monetization-gateway/)
- [Plugin guidelines — OpenAI](https://developers.openai.com/plugins/plugin-guidelines)
- [Plugin monetization — OpenAI](https://developers.openai.com/plugins/build/monetization)
- [Bringing dots to more people in ChatGPT — OpenAI (2026-12-02)](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/)
- [Powering product discovery in ChatGPT — OpenAI (2026-03-24)](https://openai.com/index/powering-product-discovery-in-chatgpt/)
- [Claude Marketplace — Claude (2026-09-23)](https://claude.com/blog/claude-marketplace)
- [Claude Marketplace 에이전트·제품 — Claude](https://claude.com/platform/marketplace)
- [MCP 공식 확장 목록](https://modelcontextprotocol.io/extensions)
- [MCP 로드맵 (2026-11-16)](https://modelcontextprotocol.io/development/roadmap)
- [에이전트 요금·패키지 개편 — Salesforce (2026-12-02)](https://www.salesforce.com/news/stories/agents-pricing-packaging-update/)
- [2027 회계연도 3분기 실적 — Salesforce (2026-12-02)](https://www.salesforce.com/news/press-releases/2026/12/02/fy27-q3-earnings/)
- [Fin 인수 계약 — Salesforce (2026-06-15)](https://www.salesforce.com/news/press-releases/2026/06/15/salesforce-signs-definitive-agreement-to-acquire-fin/)
- [Fin 인수 완료 — Salesforce (2026-09-10)](https://www.salesforce.com/news/press-releases/2026/09/10/salesforce-completes-acquisition-of-fin/)
- [Fin 요금](https://fin.ai/pricing)
- [Our customers' ambition is accelerating our growth — Sierra (2026-10-30)](https://sierra.ai/blog/our-customers-ambition-is-accelerating-our-growth)
- [Series F — Sierra (2026-11-23)](https://sierra.ai/blog/series-f-30b)
- [State of MCP Monetization 2026 — SettleGrid (2026-03)](https://settlegrid.ai/learn/state-of-mcp-2026)
- [대법원 2018두37700 판결 (2021-06-30)](https://www.law.go.kr/LSW//precInfoP.do?precSeq=233947)
- [LG유플러스·KT 과징금 소송 — 아시아경제 영문 (2023-01-17)](https://www.asiae.co.kr/en/article/2023011709350006062)
- [카카오, 정부 AI 에이전트 마켓플레이스 구축 — 아시아투데이 (2026-08-06)](https://www.asiatoday.co.kr/kn/view.php?key=20260806010001956)
- [카카오 플레이MCP 서버 31배 증가 — 전자신문 (2026-09-17)](https://www.etnews.com/20260917000296)

---

이 글은 공개 출처를 바탕으로 AI가 자동 생성한 초안을 검토해 발행했으며, 중요한 판단 전에는 연결된 원문을 확인해야 합니다.
