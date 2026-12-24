---
title: FBI "바이낸스 63억 달러 탈취는 북한 소행"…역대 최대 해킹에 김여정은 "진부한 도발", 금융위는 국내 거래소 긴급 점검
slug: 2026-11-03-binance-hack-fbi-north-korea
topic: world
published_at: 2026-11-03T12:57:00+09:00
tags:
  - 바이낸스
  - 북한
  - 해킹
  - 가상자산
  - FBI
  - 금융위원회
summary: 10월 29일(UTC) 바이낸스에서 63억~64억 달러 규모의 가상자산이 빠져나간 사건을 FBI가 북한 해킹 조직 트레이더트레이터의 소행으로 지목했다. 바이낸스는 손실을 회사 자금으로 메우겠다고 했지만 공격자가 쥔 약 32억 달러는 동결이 어렵고, 한국 금융위는 2일 국내 거래소를 긴급 점검했다.
generated_by: claude
model: claude-opus-5-5
updated_at: 2026-12-24T09:10:00+09:00
tracking:
  status: ongoing
  last_update:
    at: 2026-12-24T09:10:00+09:00
    note: FBI 가짜 기업 'CITA Lab' 공식 공지·바이낸스 확인(최종 보고서 미공개) 및 국회 디지털자산기본법 정무위 계류·해 넘김 반영
  checkpoints:
    - date: 2027-02-28
      note: 2027년 임시국회 정무위 법안소위 디지털자산기본법(2223314) 심사 결과(무과실 배상·지분 제한) 및 바이낸스 최종 보고서 확인
---

# FBI "바이낸스 63억 달러 탈취는 북한 소행"…역대 최대 해킹에 김여정은 "진부한 도발", 금융위는 국내 거래소 긴급 점검

## 한눈에 보기

세계 최대 가상자산 거래소 바이낸스에서 10월 29일(UTC, 한국시각 30일 새벽) 가상자산이 대량으로 빠져나갔다. 바이낸스는 피해를 약 63억 달러(약 8조 원대)로 추정했고, 블록체인 분석업체 Elliptic은 64억 3,000만 달러로 집계해 역사상 가장 큰 절도라고 평가했다. 2025년 2월 바이비트 해킹(14억 6,000만 달러)의 4배가 넘는다([Elliptic](https://www.elliptic.co/insights/binance-largest-hack-in-history/)).

미국 연방수사국(FBI)은 31일(현지시각) 북한 해킹 조직 '트레이더트레이터'(TraderTraitor)를 배후로 지목했고, 김정은 국무위원장의 여동생 김여정은 3일 "진부한 도발"이라고 반발했다. 바이낸스는 이용자 손실을 회사가 떠안겠다며 1일부터 출금을 단계적으로 재개했다. 지금까지 보도된 내용에서 국내 이용자의 직접 피해는 확인되지 않지만, 금융위원회는 2일 국내 거래소를 긴급 점검했다.

## 어떻게 털렸나: 키를 훔치지 않고 바이낸스 시스템이 서명하게 했다

Elliptic에 따르면 29일 오후 8시 5분(UTC)께 XRP 원장의 바이낸스 지갑 5개가 XRP 2억 3,300만 개를 공격자 주소 한 곳으로 보냈다. 이후 30분 동안 솔라나, 비트코인, 트론, 이더리움 등의 핫월렛이 잇따라 비워졌고, 오후 11시 넘어 2차 유출이 이어져 모두 11개 블록체인이 영향을 받았다. 이더리움에서만 186개 토큰, 38억 달러어치가 나갔다.

바이낸스는 초기에 "개발·운영(DevOps) 엔지니어의 노트북이 침해돼 공격자가 서비스 컨테이너에 접근해 승인되지 않은 출금 거래를 제출했을 수 있다"고 설명했다. 리처드 텡 공동 CEO는 이후 더 복잡한 공격이었다며 흔적을 지우는 악성 소프트웨어가 쓰였다고 했다([NBC News(로이터)](https://www.nbcnews.com/business/business-news/fbi-says-north-korea-was-6-billion-binance-crypto-hack-rcna606758), [CNBC](https://www.cnbc.com/2026/10/31/binance-hack-asset-coverage-withdrawals.html)). Elliptic은 온체인 기록을 근거로 공격자가 개인 키를 훔친 것이 아니라 "바이낸스 자체 시스템이 거래에 서명하게 만들었다"고 분석했다.

바이낸스는 11월 3일 초기 조사 결과를 공개하며 침입 경로를 처음 구체적으로 밝혔다([바이낸스](https://www.binance.com/en/blog/community/3229153443759566763)). 첫 고리는 6월이었다. 엔지니어 A가 검색엔진에서 찾은 AI 코딩 도구를 설치하려다 변조된 Homebrew 설치본을 내려받았다. 바이낸스는 이를 탐지해 기기를 교체하고 자격증명을 바꿨지만, A와 지갑 인프라 동료들의 정보는 이미 노출된 뒤였다. 9월에는 구직 플랫폼에서 프로젝트 책임자를 사칭한 인물이 엔지니어 B에게 접근했고, 화상 면접과 CEO 사칭자 면접을 거쳐 '과제'라며 악성 코드 저장소를 내려받게 했다. 공격자는 10월 20일 B의 컴퓨터와 사내 AI 도구를 이용해 엔지니어 A와 C를 장악했고, A에게 컨테이너 배포 권한 토큰이 있다는 것을 파악했다.

29일 오후 5시 15분(UTC)부터 공격자는 C의 컴퓨터에 로그인해 A의 자격증명으로 컨테이너를 배포하고 악성 스크립트를 실행했다. 오후 8시 5분부터 9분 사이 핫월렛 5개에서 XRP 2억 3,346만 개가 나갔고, EIP-7702로 악성 컨트랙트에 핫월렛 일부의 실행 권한도 넘겼다. 마지막 이체는 오후 11시 56분에 확정됐고, 바이낸스는 30일 0시 10분에 위임 코드를 제거했다.

## FBI "북한 책임"…김여정 "터무니없는 수사"

FBI는 성명에서 "북한이 2026년 10월 29일경 가상자산 거래소 바이낸스에서 60억 달러가 넘는 가상자산을 탈취한 책임이 있다"고 밝혔다([CBS News](https://www.cbsnews.com/news/binance-crypto-heist-withdrawals/)). 비밀경호국(USSS), 국세청 범죄수사국(IRS-CI)과 함께 트레이더트레이터가 탈취 자산을 주로 이더리움으로 바꾸는 것을 관찰했고, 탈중앙금융(DeFi)과 즉시 교환 서비스로 추가 세탁을 시도할 것으로 내다봤다. 또 이더리움 주소 600여 개, 비트코인 주소 20개 미만, 솔라나 주소 1개를 공개하며 민간 사업자에 관련 거래 차단을 요청했다([AP(ABC News)](https://abcnews.com/Business/wireStory/fbi-blames-north-korea-stolen-billions-binance-biggest-137741287), [CoinDesk](https://www.coindesk.com/policy/2026/10/31/fbi-confirms-north-korea-s-role-in-usd6-billion-binance-hack-asks-defi-community-to-block-btc-eth-sol-addresses)). Elliptic에 따르면 FBI는 앞서 바이비트와 DMM 비트코인 해킹도 같은 조직의 소행으로 지목했다. 블록체인 분석업체 TRM Labs도 사전 준비 방식과 서명을 미리 받아 한꺼번에 실행한 수법이 과거 북한 연계 사건과 닮았다고 분석했다.

북한은 3일 조선중앙통신으로 낸 김여정 담화에서 FBI 발표를 "진부한 도발"(a trite provocation), "터무니없는 수사"(an absurd rhetoric)라고 불렀다. 담화는 미국이 "세계 곳곳의 사이버 범죄를 모두 우리 소행인 것처럼 국제 여론을 오도한다"며 "심각한 정치적 도발"이라고 했고, 미국의 적대적 태도와 관련해 "여러 측면에서 재고할 문제가 있다"고 덧붙였다([AP(ABC News)](https://abcnews.com/International/wireStory/north-korea-denies-involvement-binance-hack-criticizes-fbi-137788208), [France 24](https://www.france24.com/en/asia-pacific/20261102-north-korea-rejects-us-allegations-over-6-billion-binance-crypto-heist), [ABC Australia](https://www.abc.net.au/news/2026-11-03/north-korea-denies-binance-heist-customers-withdraw-billions/107340330)).

트럼프 대통령은 FBI 발표 당일 밤 "걱정하지 않는다. 파악 중이다"라며 "북한인지 모른다"고 말했다. AP는 그가 북한 소행으로 확인될 수도 있다고 덧붙였다고 전했고, Fox Business는 "그렇다면 그들과 이야기하겠다"는 발언을 전했다([Fox Business](https://www.foxbusiness.com/technology/north-korea-responsible-6-billion-binance-cryptocurrency-hack-fbi-says)).

## 돈은 어디로: 절반 가까이 동결, 나머지는 800여 개 주소에

Elliptic은 11월 1일 오전(UTC) 기준으로 전체 탈취액의 44%인 28억 5,000만 달러가 동결·압수된 것을 확인했고, 거의 전부가 테더(USDT)와 USD코인(USDC)이라고 밝혔다. 이런 스테이블코인은 발행사가 동결할 수 있다. 다만 공격자는 동결 전에 스테이블코인 약 7억 8,600만 달러를 이더리움과 트론으로 바꿨고, 발행사가 동결할 수 없는 자산 약 32억 5,000만 달러(이더리움 약 58만 4,000개, 비트코인 1만 8,327개, XRP 2억 3,300만 개)를 800개가 넘는 주소에 나눠 들고 있다. 동결액은 집계마다 달라 CoinDesk는 24억 달러 이상, VOA는 약 30억 달러로 전했다([VOA](https://www.voakorea.com/a/8217883.html)).

Elliptic은 북한 연계 세력이 최근 몇 년간 훔친 가상자산이 65억 달러가 넘는다며, 이번 한 건으로 그 누적액이 거의 두 배가 된다고 평가했다. 다만 동결분을 뺀 실제 수익은 이보다 적다.

## 바이낸스의 대응: 회사가 부담, 출금 재개 첫날 순유출 36억 달러

바이낸스는 사고 뒤 출금을 멈췄고, 회사 자금 약 63억 4,000만 달러를 손실 보전용으로 따로 잡았다고 밝혔다. 재원은 이용자자산보호기금(SAFU), 선물 보험기금, 회사 자산이다. 텡 CEO는 "이용자가 이번 사건의 재정적 영향을 부담하지 않을 것"이라며 31일 도난 자산의 90%를 다시 채웠다고 했고, 이후 95%까지 메웠다는 설명도 나왔다. 바이낸스는 3일 게시물에서 10월 31일 기준 영향받은 토큰 자산의 98%를 채웠다고 밝혔다. CNBC는 이 수치가 공격자에게서 90%를 되찾았다는 뜻은 아니라고 짚었다.

출금은 1일 오전 6시(UTC, 한국시각 오후 3시) 비트코인 네트워크부터 다시 열렸다. 이후 이더리움, BNB, XRP 등으로 넓어졌고 3일에는 이더리움·솔라나 자산 51개가 추가됐다. BNB 스마트체인, XRP 원장, 트론 등의 일부 자산은 3일 시점에 아직 열리지 않았고, 완료 시점은 제시되지 않았다([crypto.news](https://crypto.news/binance-restores-withdrawals-for-more-ethereum-solana-tokens-after-6-3b-hack/)). 바이낸스가 밝힌 첫 9시간 30분(06:00~15:30 UTC) 출금은 46억 4,900만 달러, 입금은 10억 1,000만 달러로 순유출은 약 36억 4,000만 달러다. VOA는 로이터를 인용해 순유출을 47억 2,000만 달러로 전했는데, 두 수치의 차이는 설명되지 않았다.

## 한국: 직접 피해 보도는 없지만 '배상 공백'이 드러났다

금융위원회는 2일 오전 유영준 디지털금융정책관 주재로 금융감독원, 금융보안원, 디지털자산거래소 공동협의체(DAXA), 주요 가상자산사업자와 긴급 점검회의를 열었다. 전산 접근통제, 핫월렛 출고 승인·서명 체계, 관리자 권한 관리를 점검했고, 콜드월렛 비중 상향, 입출고 상시 모니터링과 대응 인력 확보, 비정상 접근 시도의 보고·공유, 준비금 추가 적립을 요청했다. 5일에는 금융감독원, 금융보안원, 전 금융권 협회를 불러 대책회의를 연다([뉴시스](https://newsis.com/view/NISX20261102_0003851302), [허프포스트코리아](https://www.huffingtonpost.kr/article/261746)). 블루밍비트에 따르면 업계는 외부 거래소 해킹 같은 긴급 상황에서도 출금을 빨리 멈출 수 있도록 제도적 근거를 달라고 건의했고, 금융위는 검토하기로 했다([블루밍비트](https://bloomingbit.io/feed/news/123502)).

금융위는 5일 전 금융권 간담회에서 9월 30일부터 11월 3일까지 37개사에서 40건의 침해가 신고됐고, 정보 유출 약 47만 3,000건, 자금 탈취 약 10억 원이 신고됐다고 밝혔다. 약 580개사의 IT 자산과 내부통제를 연말까지 전수 점검한다. 이억원 위원장은 보안을 "최고경영자가 직접 책임져야 할 핵심 경영과제"라고 했다([헤럴드경제](https://biz.heraldcorp.com/article/10926424)). 전수 점검은 필요하지만 배상 책임은 이 발표에서 정리되지 않았으므로, 본문이 지적한 공백은 그대로다. 이는 해석이다.

현행 가상자산이용자보호법은 이용자 자산의 80% 이상을 콜드월렛에 두도록 한다. 핫월렛 자산 가치의 5% 이상을 보상할 보험이나 준비금도 요구하며, 최소 금액은 원화마켓 거래소 30억 원, 코인마켓 거래소 등 5억 원이다. 그러나 거래소가 모든 손실을 배상할 의무는 명확하지 않다. 해킹 피해를 원칙적으로 무과실 배상하게 한 전자금융거래법은 가상자산 거래소에 적용되지 않는다. 금융위 가상자산위원회는 3월 무과실 배상책임 부과 방안을 논의했고, 금융위 관계자는 6월 도입을 검토 중이라고 말했다([헤럴드경제](https://biz.heraldcorp.com/article/10922679)). 서나윤 금융위 가상자산과장은 2일 국회 토론회에서 사고 시 책임 소재 등이 "현재 법안에서 검토하고 있는 사항"이라고 했다([헤럴드경제](https://biz.heraldcorp.com/article/10923236)).

국내 거래소의 보안 사고도 별개로 이어졌다. 헤럴드경제에 따르면 10월 고팍스와 프라뱅이 공격을 받았고 프라뱅에서는 1억 원 규모의 고객 자산이 탈취됐으며, 빗썸에서는 고객 844명의 주민등록번호와 계좌번호, 신분증 사본 등이 노출됐다.

## 11월 24~26일: 바이낸스 출금 전면 복구, 한국은 디지털자산기본법에 무과실 배상책임 담았다

바이낸스는 사고 발생 약 4주 만인 11월 26일 공식 성명을 내고 10월 보안 사고로 중단했던 출금 복구 작업을 마무리해 출금 제한 조치를 전면 해제했다고 밝혔다([BigGo Finance](https://finance.biggo.com/news/2b6f726f-a124-404a-9346-4d418de4bac5), [코인뉴스코리아](https://coinnewskorea.com/bbs/board.php?bo_table=news&wr_id=5898&me_id=28)). 일부 블록체인 네트워크는 정기 유지보수나 예정된 업그레이드로 출금이 일시 중단돼 있지만 전체 정상 거래량의 극히 일부이며 이번 해킹 복구와는 무관하다고 설명했다. 회사는 모든 고객 자산이 준비금 증명(PoR)을 통해 최소 1대1 비율로 담보된다고 재차 강조했고, '출금 신속 처리' 등을 미끼로 한 사칭 피싱에 주의하라고 당부했다. 다만 11월 3일 초기 조사 보고서 이후 별도의 외부 검증을 거친 최종 조사 보고서 공개는 11월 30일 현재 확인되지 않았다.

한국에서는 본문이 지적한 '배상 공백'을 메우는 법안이 구체화됐다. 금융위원회는 11월 24일 가상자산위원회를 열어 「디지털자산업의 혁신과 이용자 보호에 관한 법률」(디지털자산기본법) 제정안 입법 추진을 공식 발표했다([금융위원회](https://www.fsc.go.kr/no010101/88199)). 정부안은 디지털자산업자에게 금융회사 수준의 전산 안전성 확보 의무를 지우고, **해킹·전산장애 등 사고가 나면 이용자에게 무과실 손해배상책임을 지도록** 규정했다. 전산 안전성 확보 의무를 어겨 사고가 발생한 경우에는 **최대 매출액의 10%에 이르는 징벌적 과징금**을 부과할 수 있도록 했다. 금융위는 보도자료에서 업계 간담회 당시 바이낸스 해킹 같은 보안·운영 리스크가 이용자 신뢰 기반에 중대한 영향을 미칠 수 있다는 진단이 나왔다고 적었다.

정부안을 토대로 유동수 국회 정무위원장이 11월 26일 법안을 대표발의했고([이데일리](https://marketin.edaily.co.kr/News/ReadE?newsId=04418166645649656)), 국회 정무위원회는 **12월 3일 첫 공청회**를 열어 본격적인 심사에 들어간다([블루밍비트](https://bloomingbit.io/feed/news/125208)). 뉴스1 보도에 따르면 발의안에는 거래소가 통제하기 어려운 퍼블릭 블록체인 네트워크 장애의 경우 거래소가 충분한 주의의무를 다했다면 배상책임을 면제하는 예외 조항이 포함됐고, 무과실 배상책임은 법 시행일부터 기존 사업자에게도 바로 적용된다([뉴스1](https://www.news1.kr/finance/blockchain-fintech/6366147)). 배상 공백을 법 조문으로 메우려는 첫 단추가 끼워진 셈이지만, 거래소 대주주 지분 보유 한도 제한 등 다른 쟁점을 둘러싼 여야 이견이 남아 있어 공청회와 법안소위 심사에서 배상책임 조항이 원안대로 유지될지가 다음 관건이다. 이는 해석이다.

## 12월 3일 정무위 첫 공청회: 지분 20% 제한·388건 위임에 전선 쏠려, 무과실 배상은 법안소위로

국회 정무위원회(위원장 유동수)는 12월 3일 디지털자산기본법 제정안 첫 공청회를 열었지만, 핵심 쟁점은 거래소 대주주 지분 보유 한도 제한(원칙 20%, 금융위 승인 시 최대 34%)과 은행 중심 스테이블코인 발행 구조에 집중됐다([연합뉴스](https://www.yna.co.kr/view/AKR20261203164600001), [뉴시스](https://mobile.newsis.com/view/NISX20261203_0003894615)). 국민의힘 박성훈 의원은 적법하게 형성된 민간 기업 소유 구조를 사후에 강제 처분하게 하는 것은 "헌법이 규정한 재산권을 침해하는 행위"라고 비판했고, 조정훈 의원은 "실패는 개인의 몫이고 성공은 통제하고 몰수한다"며 재검토를 요구했다. 여당인 더불어민주당에서도 박민규 의원이 "국제적 정합성이 매우 떨어진다"고 지적했고, 이강일 의원은 "오히려 기존 과점 시장을 고착화할 위험성도 상당히 존재한다"며 보완책을 요구했다([연합뉴스](https://www.yna.co.kr/view/AKR20261203164600001)).

진술인 의견도 팽팽히 갈렸다. 강형구 한양대 파이낸스경영학과 교수와 민세진 동국대 경제학과 교수는 지분 상한을 "국가에 의한 적대적 M&A", "사실상 유상 몰수"라고 비판하며 미국·EU·일본처럼 대주주 적격성 심사와 행위규제로 이해상충을 관리해야 한다고 주장했다. 반면 이은상 서울대 법학전문대학원 교수는 거래소가 상장 심사·매매 체결·자산 보관·시장감시를 함께 맡는 공적 인프라여서 입법재량 범위에서 소유 분산 규제를 검토할 수 있다고 맞섰고, 유영준 금융위 디지털금융정책관은 "투명한 지배구조나 공정한 운영이 보장되는 기관 위주로 34%를 승인할 것"이라고 밝혔다([연합뉴스](https://www.yna.co.kr/view/AKR20261203123600002), [전자신문](https://www.etnews.com/20261203000325)). 무과실 손해배상책임과 관련해서는 강형구 교수가 국내 발행사·사업자는 은행 과반 지분 요건·겸업금지와 함께 해킹 사고 무과실 배상책임을 지는 반면 해외 발행사 국내 지점은 특례 등록으로 상당수 규제를 면제받는 규제 역차별('크립토 강화도조약')을 우려했다([뉴시스](https://mobile.newsis.com/view/NISX20261203_0003894615)). 아울러 박성훈 의원은 전체 140개 조문 가운데 111개 조문에서 총 388건(대통령령 361건·금융위 고시 27건)을 하위법령에 위임했다고 지적했고, 유동수 위원장은 금융위로부터 주요 위임 사항의 세부 정책 방향을 제출받아 법안심사소위원회에서 논의를 이어가기로 했다([뉴시스](https://mobile.newsis.com/view/NISX20261203_0003894615), [전자신문](https://www.etnews.com/20261203000325)).

바이낸스 해킹이 드러낸 '이용자 배상 공백'을 메우는 무과실 손해배상책임·징벌적 과징금(최대 매출 10%) 조항은 여야 모두 반대 목소리가 큰 대주주 지분 제한·은행 과반 발행·과도한 하위법령 위임 논란에 가려 공청회에서 충분한 세부 검증을 받지 못했다. 정부안이 여러 고강도 규제를 한 법안에 묶어 놓은 만큼, 법안심사소위에서 지분 제한 조항을 둘러싼 대치가 길어지면 이용자 배상 체계 입법까지 함께 지연되거나 타협 과정에서 약화될 위험이 있다. 이는 해석이다.

## 12월 17~24일: FBI가 밝힌 위장 기업 'CITA Lab', 국회 디지털자산기본법은 해 넘긴다

사건 배후의 침입 경로는 미 사법당국의 공식 경보로 구체적 실체가 드러났다. FBI 인터넷범죄신고센터(IC3)는 12월 17일 공공 서비스 공지(`I-121726-PSA`)를 내고 북한 해킹 조직 트레이더트레이터가 최소 2026년 7월 말부터 **'CITA Lab'**이라는 가짜 블록체인 인프라 기업을 운영하며 가상자산 기업의 개발·운영(DevOps) 직원을 노렸다고 발표했다([FBI IC3](https://www.ic3.gov/PSA/2026/PSA261217)). FBI에 따르면 공격자는 웹사이트와 링크드인·중국 구직 플랫폼 마이마이(Maimai)·Job3.co·X·미디엄(Medium) 등에 채용 공고를 올리고 직접 메시지를 보내 가짜 면접과 코드 리뷰 과제를 진행하면서 `git.citalab.com`·`git.citalab.net` 저장소를 복제·실행하도록 유도해 악성코드를 심고 자격증명을 탈취했다. 관련 인프라는 10월 중단됐고 FBI가 피해 기업들에 통보한 뒤 추가 피해 예방을 위해 도메인(`citalab.com`, `citalab.net` 등)을 공개했다([FBI IC3](https://www.ic3.gov/PSA/2026/PSA261217)). 12월 21일 블룸버그 보도(Insurance Journal 전재)에서 바이낸스 대변인은 11월 3일 초기 조사 발표에서 익명으로 적었던 위장 회사가 바로 **CITA Lab**이며, 마이마이를 통한 직원 접근과 조사 세부 사항을 법 집행기관과 공유했다고 확인했다([Bloomberg / Insurance Journal](https://www.insurancejournal.com/news/international/2026/12/21/896612.htm)). 바이낸스는 단일 기기·계정 침해로 핵심 인프라와 고객 자산이 뚫리지 않도록 다층 방어(defense in depth) 보안 체계 개편을 추진 중이라고 밝혔으나, 외부 검증을 거친 최종 조사 보고서는 12월 24일 현재까지 공개하지 않았다.

한국 국회의 배상 공백 입법은 연내 처리가 무산돼 해를 넘기게 됐다. 국회 의안정보시스템에 따르면 유동수 정무위원장이 11월 26일 대표발의한 「디지털자산업의 혁신과 이용자 보호에 관한 법률안」(의안번호 2223314)은 12월 3일 공청회 이후 12월 24일 현재까지 정무위원회 소관위 심사 단계에 계류돼 있으며 의결 결과는 없다([국회 의안정보시스템](https://likms.assembly.go.kr/bill/billDetail.do?billId=PRC_D5BD6C07B5484BB0989ED8EB04B59B)). 거래소 대주주 지분 보유 한도(원칙 20%, 예외 최대 34%)와 은행 과반 컨소시엄 중심의 원화 스테이블코인 발행 구조를 둘러싼 이견이 좁혀지지 않으면서 연내 법안소위 통과와 본회의 처리는 사실상 어려워졌다는 평가가 나온다([뉴시스](https://mobile.newsis.com/view/NISX20261223_0003921170)). 공청회 직후 본문이 우려했듯, 지분 제한 조항을 둘러싼 대치가 길어지면서 바이낸스 해킹을 계기로 시급성이 부각된 이용자 무과실 손해배상책임 입법까지 함께 2027년으로 밀린 셈이다. 이는 해석이다.

## 의미

이번 사건의 교훈은 금액보다 경로에 있다. Elliptic의 분석대로라면 공격자는 키를 빼내지 않고 정상 서명 시스템을 움직였다. 지갑 비율 규제와 키 보관만으로는 막기 어렵고, 승인 절차와 내부 권한, 개발자 단말까지 함께 봐야 한다는 뜻이다. 금융위가 콜드월렛 비중과 함께 서명 체계와 권한 관리를 점검한 것도 같은 맥락으로 읽힌다.

바이낸스의 조사 결과는 이 판단을 뒷받침하면서 더 불편한 사실을 보탠다. 바이낸스는 넉 달 전 첫 침해를 잡아냈고 기기와 자격증명도 바꿨다. 그래도 이미 나간 동료 정보까지 되돌릴 수는 없었고, 공격자는 그 정보로 다음 표적을 고를 수 있었다. 한 번 막은 사고를 끝난 사고로 다루면 안 되는 이유다. 시작점이 금고 근처가 아니라 개발자가 AI 코딩 도구를 찾아 설치하고 이직 제안에 응한 일상적인 순간이었다는 점도 금고 규제로는 닿지 않는 영역이다. 이는 해석이며, 바이낸스의 설명은 자체 초기 조사 결과로 외부 검증을 거치지 않았다.

이용자 입장에서 '손실 전액 보전'은 바이낸스의 재무 여력과 결정에 따른 것이다. 같은 규모의 사고가 국내 거래소에서 나면 법이 요구하는 준비금으로는 감당하기 어렵고 배상 의무도 불분명하다. 디지털자산기본법 논의에 배상책임이 어떻게 담기느냐가 다음 쟁점이다. 이는 해석이다.

## 확인할 점

- FBI 성명 원문은 접속이 막혀 직접 열지 못했고 AP, CBS, CoinDesk, Fox Business의 인용으로 확인했다.
- 피해액은 바이낸스 약 63억 달러, TRM Labs 약 63억 6,000만 달러(헤럴드경제 인용), Elliptic 64억 3,000만 달러로 다르다. Elliptic 수치는 도난 시점 기준 온체인 집계다.
- 공격 경로는 바이낸스가 3일 공개한 초기 조사 결과와 Elliptic의 분석에 기댄 것이다. 바이낸스 게시물은 최종 보고서가 아니며 외부 감사 결과도 아니다. 게시물은 배후를 FBI 정보를 인용해 전한다.
- 보전 비율(90%, 95%, 98%)은 시점과 매체마다 다르고 공격자에게서 되찾은 비율이 아니다. 순유출 36억 4,000만 달러는 바이낸스 자체 수치이며, VOA가 전한 47억 2,000만 달러와의 차이는 확인하지 못했다.
- AP와 France 24 등은 김여정 담화를 '부인'으로 보도했지만, 인용된 담화 문장에는 관여를 직접 부인하는 표현이 확인되지 않는다. 담화 문장은 영문 보도를 옮긴 것으로 조선중앙통신 원문과 다를 수 있다.
- 가격 급락과 시장 영향은 CBS와 NBC가 금요일(30일) 주요 가상자산이 떨어졌다고 전했지만 날짜가 분명한 수치를 찾지 못해 넣지 않았다.
- 국내 이용자·거래소의 직접 피해가 없다는 공식 발표를 확인한 것은 아니며, 읽은 보도에 직접 피해 내용이 없다는 뜻이다. 업비트와 빗썸의 공지 원문도 확인하지 못했다.
- (갱신) 바이낸스 11월 26일 출금 전면 해제 공지 원문은 접속 제한으로 직접 열지 못해 BigGo Finance와 코인뉴스코리아 보도로 교차 확인했다. 12월 17일 FBI IC3 공공 서비스 공지(`I-121726-PSA`) 원문은 직접 확인했으나, 11월 3일 초기 조사 보고서 이후 별도의 외부 검증을 거친 바이낸스의 최종 조사 보고서 공개는 12월 24일 현재도 확인되지 않았다. 국회 의안정보시스템(2223314호)상 디지털자산기본법은 12월 24일 현재 정무위원회 계류 상태이며, 다음 법안심사소위 개최 일정은 확정되지 않았다.

## 갱신 기록

- 2026-11-04: 바이낸스 초기 조사 결과(변조된 설치본과 가짜 면접에서 컨테이너 배포까지의 경로, 98% 보충)와 3일 출금 추가 재개 반영
- 2026-11-05: 금융위 5일 전 금융권 간담회 결과 반영, 11월 5일 확인 일정 제거
- 2026-11-30: 11월 26일 바이낸스 출금 제한 전면 해제(최종 조사 보고서 미공개), 11월 24일 금융위 디지털자산기본법 제정안 발표(무과실 손해배상책임·매출 최대 10% 징벌적 과징금)와 26일 유동수 정무위원장 대표발의·12월 3일 공청회 일정 반영. 11월 30일 확인 일정을 12월 3일로 변경
- 2026-12-03: 국회 정무위 디지털자산기본법 첫 공청회 결과(거래소 대주주 지분 20% 제한 여야·진술인 격론, 무과실 배상책임 국내외 역차별 우려, 하위법령 388건 위임 지적과 법안심사소위 회부 방침) 반영. 12월 3일 확인 일정을 12월 24일로 변경
- 2026-12-24: FBI IC3 공식 공지(`I-121726-PSA`, 북한 위장 기업 'CITA Lab' 공개)·바이낸스 대변인 확인(최종 조사 보고서 미공개) 및 국회 의안정보시스템상 디지털자산기본법(2223314호) 정무위 계류·연내 처리 무산 반영. 12월 24일 확인 일정을 2027년 2월 28일로 변경

## 출처

- [North Korean TraderTraitor Operated Fictitious Company "CITA Lab" to Target Blockchain and Cryptocurrency Company DevOps Employees (I-121726-PSA) — FBI IC3 (2026-12-17)](https://www.ic3.gov/PSA/2026/PSA261217)
- [The Mystery Firm Behind a Record $6.3 Billion Heist at Binance — Bloomberg / Insurance Journal (2026-12-21)](https://www.insurancejournal.com/news/international/2026/12/21/896612.htm)
- [의안번호 2223314 「디지털자산업의 혁신과 이용자 보호에 관한 법률안」 — 국회 의안정보시스템 (2026-12-24 확인)](https://likms.assembly.go.kr/bill/billDetail.do?billId=PRC_D5BD6C07B5484BB0989ED8EB04B59B)
- [코인 법안도 합병도 '제자리걸음'…해 넘기는 디지털자산 숙제 — 뉴시스 (2026-12-23)](https://mobile.newsis.com/view/NISX20261223_0003921170)

- [디지털자산법 공청회서 與도 규제 적정성 우려…국힘 "재산권 침해" — 연합뉴스 (2026-12-03)](https://www.yna.co.kr/view/AKR20261203164600001)
- [디지털자산법 공청회 격론…거래소 대주주 지분 20% 제한 쟁점 — 연합뉴스 (2026-12-03)](https://www.yna.co.kr/view/AKR20261203123600002)
- ["실패는 개인 몫, 성공은 국가 통제"…디지털자산기본법 공청회서 격론(종합) — 뉴시스 (2026-12-03)](https://mobile.newsis.com/view/NISX20261203_0003894615)
- [디지털자산법 정부안, 국회서 지분 제한·은행 과반 규제 도마 — 전자신문 (2026-12-03)](https://www.etnews.com/20261203000325)
- [「디지털자산업의 혁신과 이용자 보호에 관한 법률」 제정안 입법 추진 — 금융위원회 (2026-11-24)](https://www.fsc.go.kr/no010101/88199)
- [유동수, 디지털자산기본법 대표발의…"최대한 빨리 처리" — 이데일리 (2026-11-26)](https://marketin.edaily.co.kr/News/ReadE?newsId=04418166645649656)
- [국회, 내달 3일 '디지털자산기본법' 공청회 개최 — 블루밍비트 (2026-11-27)](https://bloomingbit.io/feed/news/125208)
- [코인거래소 '무과실 배상책임' 예외 뒀다…블록체인 장애 땐 면책 — 뉴스1 (2026-11-25)](https://www.news1.kr/finance/blockchain-fintech/6366147)
- [Binance Fully Resumes Withdrawals About Four Weeks After $6.3 Billion Hack — BigGo Finance (2026-11-26)](https://finance.biggo.com/news/2b6f726f-a124-404a-9346-4d418de4bac5)
- [바이낸스, 63억달러 규모 해킹 발생 4주 만에 고객 출금 서비스 전면 복구 — 코인뉴스코리아 (2026-11-27)](https://coinnewskorea.com/bbs/board.php?bo_table=news&wr_id=5898&me_id=28)
- [금융위 전 금융권 간담회 — 헤럴드경제](https://biz.heraldcorp.com/article/10926424)
- [29 October 2026 Binance Security Incident: Initial Findings and Response Update — 바이낸스](https://www.binance.com/en/blog/community/3229153443759566763)
- [Binance restores withdrawals for more Ethereum, Solana tokens after $6.3B hack — crypto.news](https://crypto.news/binance-restores-withdrawals-for-more-ethereum-solana-tokens-after-6-3b-hack/)
- [The largest theft in history: North Korea likely behind the $6.4 billion Binance hack — Elliptic](https://www.elliptic.co/insights/binance-largest-hack-in-history/)
- [FBI says North Korea was behind the $6.3 billion Binance crypto hack — NBC News(로이터)](https://www.nbcnews.com/business/business-news/fbi-says-north-korea-was-6-billion-binance-crypto-hack-rcna606758)
- [FBI blames North Korea for stolen billions from Binance — AP(ABC News)](https://abcnews.com/Business/wireStory/fbi-blames-north-korea-stolen-billions-binance-biggest-137741287)
- [FBI confirms North Korea's role in $6 billion Binance hack — CoinDesk](https://www.coindesk.com/policy/2026/10/31/fbi-confirms-north-korea-s-role-in-usd6-billion-binance-hack-asks-defi-community-to-block-btc-eth-sol-addresses)
- [FBI says North Korea stole over $6 billion in Binance crypto hack — Fox Business](https://www.foxbusiness.com/technology/north-korea-responsible-6-billion-binance-cryptocurrency-hack-fbi-says)
- [Binance resumes withdrawals following $6.3 billion hack — CNBC](https://www.cnbc.com/2026/10/31/binance-hack-asset-coverage-withdrawals.html)
- [Binance resumes withdrawals for some major cryptocurrencies after $6 billion heist — CBS News](https://www.cbsnews.com/news/binance-crypto-heist-withdrawals/)
- [North Korea denies involvement in Binance hack — AP(ABC News)](https://abcnews.com/International/wireStory/north-korea-denies-involvement-binance-hack-criticizes-fbi-137788208)
- [North Korea rejects US allegations over $6 billion Binance crypto heist — France 24](https://www.france24.com/en/asia-pacific/20261102-north-korea-rejects-us-allegations-over-6-billion-binance-crypto-heist)
- [North Korea dismisses Binance heist allegations as 'absurd' US rhetoric — ABC Australia](https://www.abc.net.au/news/2026-11-03/north-korea-denies-binance-heist-customers-withdraw-billions/107340330)
- [바이낸스 출금 재개…FBI "사상 최대 가상자산 탈취, 북한 소행" — VOA](https://www.voakorea.com/a/8217883.html)
- [美 FBI "바이낸스 8조원대 해킹, 북한 소행" — 헤럴드경제](https://biz.heraldcorp.com/article/10921477)
- [금융위, '바이낸스 해킹' 관련 코인거래소 소집해 긴급 회의 — 뉴시스](https://newsis.com/view/NISX20261102_0003851302)
- [금융위 긴급회의 열고 국내 가상자산사업자 점검 — 허프포스트코리아](https://www.huffingtonpost.kr/article/261746)
- [금융위, 바이낸스 해킹에 국내 거래소 긴급 점검…출금 제한 확대 검토 — 블루밍비트](https://bloomingbit.io/feed/news/123502)
- [바이낸스, 손실 다 책임진다는데…한국은 배상책임 '공백' — 헤럴드경제](https://biz.heraldcorp.com/article/10922679)
- [금융위 "가상자산 해킹 사고 책임 소재, 2단계 법안 제정되면 검토" — 헤럴드경제](https://biz.heraldcorp.com/article/10923236)

---

이 글은 공개 출처를 바탕으로 AI가 자동 생성한 초안을 검토해 발행했으며, 중요한 판단 전에는 연결된 원문을 확인해야 합니다.
