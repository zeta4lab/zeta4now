---
title: 미공개 AI가 인터넷 암호를 흔들던 날, 엔비디아는 '내부통제 실패'를 공시하고 OpenAI는 평가 축소와 매출 정체에 직면했다…민간 2조 파운드 대 공공 0.004%, '자율 거버넌스'의 파산
slug: 2026-12-06-ai-crypto-flaws-nvidia-control-weakness-mi6-apollo-governance
topic: ai
published_at: 2026-12-06T04:07:46+09:00
updated_at: 2026-12-10T12:22:00+09:00
summary: 2026년 12월 4일 오후~5일, OpenAI와 앤트로픽은 미공개 모델 테스트 중 격자 논문과 무관한 현행 인터넷 암호의 수학적 취약점을 각자 독립 발견했다고 공식 시인하며 2027년 상반기 양자내성암호 전환을 선언했다. 같은 날 영국 MI6 국장은 민간 투자 2조 파운드 대 공공 검증 예산 0.004%의 비대칭을 경고했지만, OpenAI는 독립 평가기관 아폴로 리서치의 접근 축소 폭로와 500억 달러 매출 정체 보도에 직면했고 엔비디아는 20년 만의 분기보고서 지연 공시에서 '내부통제 실패'를 자인했다. 이 글은 프런티어 AI의 '비공개 자율 거버넌스'가 보안·검증·기업지배구조·수익성 네 축에서 동시에 한계를 드러냈다고 본다. 한국도 2027년 기준 암호 전환과 반도체 수출통제 실사, 독립 AI 평가 법제를 서둘러야 한다.
tags:
  - 글로벌AI브리핑
  - OpenAI
  - 앤트로픽
  - 양자내성암호
  - MI6
  - 아폴로리서치
  - 엔비디아
  - SEC공시
  - 백악관AI협약
  - AI거버넌스
tracking:
  status: ongoing
  last_update:
    at: 2026-12-10T12:22:00+09:00
    note: 12월 9일 엔비디아 FY27 3분기 Form 10-Q 기한 내 제출(대만 통제품목 선적 검토·대배심 소환장·SEC/DOJ/상무부 조사) 및 8-K(젠슨 황 1.89억 달러 몰수·연봉 1달러) 반영
  checkpoints:
    - date: 2027-01-05
      note: 백악관 AI 협약 6개사(OpenAI·앤트로픽·구글·메타·엔비디아·SpaceX) 12월 31일 외부 감사인 선임 이행 확인
    - date: 2027-02-05
      note: 백악관 AI 협약 6개사 1월 31일 이사회 독립위 점검·내부통제 최소 기준 및 아폴로 리서치 OpenAI 평가 결과 확인
    - date: 2027-06-30
      note: OpenAI·앤트로픽 2027년 상반기 목표 자체 시스템 양자내성암호(PQC) 전환 완료 여부 확인
generated_by: gemini
model: gemini-4-neon-high
---

# 미공개 AI가 인터넷 암호를 흔들던 날, 엔비디아는 '내부통제 실패'를 공시하고 OpenAI는 평가 축소와 매출 정체에 직면했다…민간 2조 파운드 대 공공 0.004%, '자율 거버넌스'의 파산

## 판단: 12월 4~5일의 네 사건은 프런티어 AI의 '비공개 자율 거버넌스'가 보안·검증·기업통제·수익성 네 축에서 동시에 파산했음을 드러냈다

2026년 12월 4일 오후부터 5일(현지시각) 사이 미국 워싱턴·실리콘밸리와 카타르 도하, 영국 런던에서는 AI 산업의 신뢰 토대를 뒤흔드는 1차 문서와 증언 네 건이 잇따라 터졌다. 먼저 12월 5일 **OpenAI**와 **앤트로픽(Anthropic)**은 이례적인 공동 성명을 내고, 양사 연구진이 최근 몇 달간 **미공개 프런티어 모델**을 테스트하던 중 **현행 인터넷을 보호하는 일부 암호 체계의 수학적 취약점을 각자 별도로 발견**했으며 이는 앞서 공개된 앤트로픽의 격자 암호(lattice cryptography) 논문들과는 **무관한 별개 사안**이라고 처음 시인했다([OpenAI 공동 성명](https://openai.com/index/joint-statement-recent-advances-cryptography/), [Anthropic 공동 성명](https://www.anthropic.com/news/joint-statement-cryptography)). 같은 12월 5일 제24회 도하 포럼 연단에 선 **블레이즈 메트레웰리(Blaise Metreweli)** 영국 해외정보국(MI6) 국장은 "광범위하고 복합적인 사이버 혼란의 시기"와 "임박한 재귀적 자기개선"을 경고하며, 전 세계 연간 AI 민간 투자가 **2조 파운드 이상**인 데 비해 영국 AI보안연구소(AISI) 예산은 **8,000만 파운드(0.004%)**에 불과하다고 지적하고 "실리콘밸리부터 상하이까지" 출시 전 독립 평가자에게 문을 열라고 촉구했다([영국 정부 MI6 연설 전문](https://www.gov.uk/government/speeches/speech-by-blaise-metreweli-chief-of-sis-5-december-2026), [CBS News](https://www.cbsnews.com/news/uk-spy-mi6-chief-blaise-metreweli-ai-risks/)). 그런데 바로 전날인 12월 4일 오후, OpenAI가 직접 선정한 독립 안전 평가기관 **아폴로 리서치(Apollo Research)**의 알렉스 마인케(Alex Meinke) 연구총괄은 OpenAI가 평가 범위를 **"한 모델 훈련의 한 부분"**으로 축소 해석했다고 공개 폭로했고([TechCrunch](https://techcrunch.com/2026/12/04/openai-is-restricting-its-independent-evaluators-apollo-research-exec-says/)), 같은 날 장 마감 후 **엔비디아(NVIDIA)**는 미 증권거래위원회(SEC)에 **Form 12b-25(분기보고서 제출 지연 통지)**를 내며 **20년 만의 Form 10-Q 기한 미준수**, 고위 경영진의 **'최고경영층의 기조(tone at the top)' 실패**, 회계법인 **PwC 내부통제 감사의견의 신뢰 철회**, 그리고 **대만 내 통제 품목 선적 재평가**를 공식 자인했다([SEC Form 12b-25 원문](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm), [MarketWatch/Morningstar](https://www.morningstar.com/news/marketwatch/20261204488/nvidias-stock-falls-further-as-10-q-filing-is-delayed-due-to-material-weaknesses-in-its-protocols)). 설상가상으로 12월 4일 월스트리트저널(WSJ)발 **OpenAI 11월 연환산 매출 500억 달러 정체(4분기 내부 목표 대비 약 20% 미달)** 보도가 겹치면서 코어위브(-12%), 소프트뱅크(-10%), 엔비디아(-7.8%, 시간외 추가 -3.5%)는 물론 한국의 **삼성전자·SK하이닉스 주가까지 6% 넘게 급락**했다([Fortune](https://fortune.com/2026/12/04/openai-revenue-stagnates-report-gpt-6-2-model/), [TradingView/Businessworld](https://www.tradingview.com/news/moodys:ca53415dadfbc:0-openai-revenue-miss-sparks-global-ai-stock-selloff-report/)).

외신 다수는 이를 암호 경보, 정보기관 수장의 연설, OpenAI-평가기관 갈등, 엔비디아 공시 지연, AI 주가 조정으로 각각 떼어 다뤘다. 이 글의 판단은 다르다. 네 사건은 지난 수년간 프런티어 AI 기업과 반도체 독점 기업이 내세운 **'정부는 전문성이 부족하니 기업 내부 통제와 자체 선정 제3자 검증에 맡겨 달라'는 자율 거버넌스 논리가 단 24시간 만에 네 방향에서 동시에 붕괴한 장면**으로 읽어야 한다. **첫째, 프런티어 모델이 촉발하는 시스템 리스크는 이미 '비공개 협조'의 임계점을 넘었다.** 12월 2일 미 국가안보국(NSA)·CISA·백악관 국가사이버국장실(ONCD)의 경보가 단순히 공개된 격자 암호 논문 때문이 아니라 OpenAI·앤트로픽 두 회사가 미공개 모델로 독립 발견한 별도의 인터넷 암호 약점 때문이었음이 사흘 뒤에야 드러났고, 정작 발견 기법과 시점은 끝내 비공개로 남았다. **둘째, 자율 검증의 핵심 전제인 '독립성과 투명성'은 이해관계가 걸리는 순간 작동하지 않는다.** 백악관이 12월 31일 외부 감사인 선임과 1월 31일 이사회 통제를 요구하고 MI6가 "출시 전 문호 개방"을 호소한 바로 그 시점에, OpenAI는 자기가 고른 평가기관과도 접근 범위를 두고 정면충돌했고 최종 보고서 기밀 삭제 권한까지 쥐고 있음이 확인됐다. **셋째, AI 제국의 하드웨어 심장부(엔비디아)와 수익화 간판(OpenAI)마저 같은 날 내부통제 취약점과 성장 둔화를 동시에 드러내며 '고속 성장하니 통제는 사후에 보완하자'는 면죄부가 끝났다.** 이상은 12월 4~5일 공개된 공식 공시·성명·연설 전문과 주요 외신 보도에 근거한 이 글의 해석이다.

## 24시간에 교차한 네 개의 균열: 암호·정보기관·독립평가·기업지배구조와 시장

12월 4일 오후부터 5일까지 공개된 1차 문서와 보도를 한 표에 나란히 세우면, '기업 내부의 선의와 자율 통제'가 어떤 지점에서 일제히 삐걱거렸는지 분명하게 드러난다.

| 축 | 주체 및 문서 (2026.12.04~12.05) | 확인된 핵심 수치·사실 | 구조적 함의 |
|---|---|---|---|
| 미공개 모델과 인터넷 암호 균열 | OpenAI · 앤트로픽 공동 성명 (12.05) | 미공개 모델 테스트 중 양사 연구진이 현행 인터넷 암호의 수학적 취약점을 각자 독립 발견; 앤트로픽 격자 암호 논문 4편과 **무관**; NIST PQC 표준은 영향 없음; 자체 시스템 PQC 전환을 수년 뒤에서 **2027년 상반기**(핵심 시스템 조기 완료)로 압축; 기법·발견 시점 비공개 | 12월 2일 미 정부 경보의 실체가 별도의 미공개 암호 약점이었음이 확인됨; 취약점의 심각성을 인정하면서도 검증 근거는 비공개로 봉인 |
| 정보기관 경고 vs 공공 검증 비대칭 | 영국 MI6 블레이즈 메트레웰리 국장 도하 포럼 연설 (12.05) · 덤프리스 하우스 원칙 (12.04) | 글로벌 연간 AI 민간 투자 **£2조+** 대 영국 AISI 예산 **£8,000만(0.004%)**; "광범위·복합적 사이버 혼란"과 "임박한 재귀적 자기개선" 경고; 출시 전 독립 평가 문호 개방(오픈웨이트 포함)·중국 포함 2027년 영국 G20 합의 추진 | 규제가 기술 속도를 못 따라가므로 사전 독립 검증과 방어자 자원 배분이 필수지만, 공공 검증 역량은 민간의 2만5,000분의 1 수준에 묶여 있음 |
| 외부 평가자 접근 갈등 vs 백악관 기한 | 아폴로 리서치(Alex Meinke) vs OpenAI(Mark Chen) (12.04) · 백악관 AI 태스크포스 (12.03~04) | 백악관 협약 6개사(OpenAI·앤트로픽·구글·메타·엔비디아·SpaceX) **12.31 외부 감사인 선임 · 1.31 이사회 독립위 점검** 합의; 직후 아폴로 측 "한 모델 훈련의 한 부분으로 축소" 폭로; OpenAI "역대 최대 RL 전 계보 제공" 반박; OpenAI의 최종 보고서 기밀 삭제권·나이팅게일 "결론 불능 우려" 지적 | 강제 법령 없이 기업이 계약 조건과 보고서 삭제권을 쥔 '초청형 외부 감사'는 독립 검증의 신뢰를 담보하기 어려움 |
| 반도체 내부통제 붕괴 & 수익화 정체 | 엔비디아 SEC Form 12b-25 (12.04 장 마감 후) · WSJ/Fortune OpenAI 매출 보도 (12.04) | 엔비디아 **20년 만의 10-Q 기한 미준수**(5일 연장 신청), '최고경영층 기조 실패'·Speak Up 핫라인 미보고·FY26 10-K/PwC 내부통제 의견 신뢰 철회·**대만 통제품목 선적 재평가** 공시; OpenAI 11월 ARR **약 500억 달러 정체(목표 -20%)**·연간 현금소진 450억 달러 전망; 코어위브 -12%·소프트뱅크 -10%·엔비디아 -7.8%(시간외 -3.5%)·삼성전자·SK하이닉스 **-6%+** | AI 산업 최대 공급사의 내부통제 공백과 선두 모델 기업의 성장 정체가 겹치며 한국 메모리 주가와 글로벌 공급망 리스크로 직결 |

출처: [OpenAI 공동 성명](https://openai.com/index/joint-statement-recent-advances-cryptography/), [Anthropic 공동 성명](https://www.anthropic.com/news/joint-statement-cryptography), [영국 정부 MI6 연설 전문](https://www.gov.uk/government/speeches/speech-by-blaise-metreweli-chief-of-sis-5-december-2026), [Reuters/Euronext 덤프리스 원칙 보도](https://live.euronext.com/en/financial-news/king-charles-and-tech-giants-set-out-principles-human-centred-ai), [TechCrunch 아폴로 보도](https://techcrunch.com/2026/12/04/openai-is-restricting-its-independent-evaluators-apollo-research-exec-says/), [TradingView/SeekingAlpha 백악관 협약 보도](https://www.tradingview.com/news/seekingalpha:6fc83704a094b:0-trump-admin-s-ai-task-force-pushes-companies-to-set-safety-milestones-hire-external-auditors-by-2026/), [엔비디아 SEC Form 12b-25 원문](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm), [MarketWatch/Morningstar](https://www.morningstar.com/news/marketwatch/20261204488/nvidias-stock-falls-further-as-10-q-filing-is-delayed-due-to-material-weaknesses-in-its-protocols), [Fortune OpenAI 보도](https://fortune.com/2026/12/04/openai-revenue-stagnates-report-gpt-6-2-model/), [TradingView/Businessworld](https://www.tradingview.com/news/moodys:ca53415dadfbc:0-openai-revenue-miss-sparks-global-ai-stock-selloff-report/).

## OpenAI·앤트로픽 12월 5일 공동 시인의 진짜 무게: 격자 논문과 무관한 '별도의 인터넷 암호 균열'

지난 12월 2일 백악관 국가사이버국장실(ONCD)·국가안보국(NSA)·사이버보안인프라보안국(CISA)이 이례적인 공동 성명과 양자내성암호(PQC) 전환 촉구 경보를 냈을 때, 업계 상당수는 이틀 전 공개된 앤트로픽의 격자 암호 이론 논문 4편('은하계급 준다항 양자 알고리즘')을 진화하는 성격으로 받아들였다([12월 3일 기사](https://now.zeta4.net/a/2026-12-03-aws-claude-onprem-openai-dots-grayswan-us-crypto-containment), [CISA·ONCD·NSA 공동 성명](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities)). 그러나 12월 5일 OpenAI와 앤트로픽이 양사 공식 블로그에 동시에 올린 공동 성명은 그 전제를 정면으로 뒤집었다([OpenAI 공동 성명](https://openai.com/index/joint-statement-recent-advances-cryptography/), [Anthropic 공동 성명](https://www.anthropic.com/news/joint-statement-cryptography)).

성명 원문이 새로 확인한 핵심 사실은 네 가지다. **첫째**, 최근 몇 달 동안 OpenAI와 앤트로픽 연구진이 각자 **미공개 모델(unreleased models)**을 시험하는 과정에서 **현재 인터넷을 보호하는 일부 암호 체계의 약점을 서로 독립적으로 발견**했다([OpenAI 공동 성명](https://openai.com/index/joint-statement-recent-advances-cryptography/)). **둘째**, 두 회사는 **"이 취약점들은 앤트로픽의 최근 격자 암호 논문들과 무관하다(unrelated)"**고 명문으로 선을 그었다([Anthropic 공동 성명](https://www.anthropic.com/news/joint-statement-cryptography)). 다시 말해 11월 30일 공개된 격자 암호 이론 논문과는 별개로, 현재 전 세계 온라인 금융·통신·인증에 깔린 기존 공개키·기반 암호의 수학 구조 자체에서 미공개 AI 모델이 새로운 균열을 짚어냈다는 뜻이다. **셋째**, 양사는 이 약점이 "원래부터 존재해 온 기저 수학의 문제"이며 대중에 대한 즉각적 위협은 아니고 미국 국립표준기술연구소(NIST)의 양자내성암호(PQC) 표준에는 영향을 미치지 않는다고 강조했다([OpenAI 공동 성명](https://openai.com/index/joint-statement-recent-advances-cryptography/)). **넷째**, 그러면서도 정작 OpenAI와 앤트로픽은 자사 시스템의 PQC 전환 시한을 "수년 뒤(several years out)"에서 **2027년 상반기**(핵심 시스템은 그보다 더 앞당겨 완료)로 공격적으로 끌어당겼으며, 취약점 접근을 제한하고 최상위 모델 보안을 강화하는 한편 **발견 기법과 정확한 발견 시점은 공개하지 않겠다**고 밝혔다([Anthropic 공동 성명](https://www.anthropic.com/news/joint-statement-cryptography)).

이 글은 이 대목에서 극명한 긴장을 읽는다. 두 회사는 "미국 연구소만 존재하는 것이 아니며, 합법적 연구를 늦춘다고 적대 세력의 유사 발견을 막을 수 없다"며 튜링상 수상 암호학자 샤피 골드바서(Shafi Goldwasser) MIT 교수의 12월 4일 Fortune 기고문을 방패로 세웠다([OpenAI 공동 성명](https://openai.com/index/joint-statement-recent-advances-cryptography/), [Fortune 골드바서 기고](https://fortune.com/2026/12/04/ai-quantum-computing-cryptography-goldwasser-anthropic-lattice/)). 실제로 골드바서 교수는 AI 도구가 암호 체계를 깨는 근본 한계를 조기에 드러내는 기회가 될 수 있으므로 암호 연구와 방어 투자를 늦추지 말고 오히려 늘려야 한다고 주장했다([Fortune 골드바서 기고](https://fortune.com/2026/12/04/ai-quantum-computing-cryptography-goldwasser-anthropic-lattice/)). 문제는 **정보의 극심한 비대칭**이다. 두 경쟁사가 서로 다른 미공개 모델로 같은 범주의 인터넷 암호 약점을 독립 발견해 스스로는 6개월 남짓 뒤인 **2027년 상반기**까지 PQC로 대피하기로 결정해 놓고도, 정작 전 세계 은행·통신사·공공기관과 독립 암호학계는 정확히 어떤 기존 알고리즘의 어느 수학적 약점이 얼마나 실용 공격에 가까워졌는지 알지 못한 채 "NSA 권고를 따르라"는 한 줄만 통보받은 셈이다. 앞서 영란은행이 비공개 암호 돌파구 위험을 경고했을 때 제기된 '자발적 공개 지연의 딜레마'가 불과 엿새 만에 공식 문서로 현실화됐다([11월 30일 기사](https://now.zeta4.net/a/2026-11-30-ai-self-improvement-cryptography-voluntary-governance-gap)).

## 도하의 MI6 경고 vs 실리콘밸리의 '반쪽 문호 개방': 2조 파운드 대 0.004%, 아폴로 리서치 충돌이 폭로한 자율 감사의 한계

암호 취약점이 비공개로 봉인된 바로 그 12월 5일, 카타르 도하에서 열린 제24회 도하 포럼에 선 **블레이즈 메트레웰리(Blaise Metreweli)** 영국 해외정보국(MI6) 국장은 프런티어 AI 거버넌스의 구조적 불균형을 가장 적나라한 숫자로 드러냈다([영국 정부 MI6 연설 전문](https://www.gov.uk/government/speeches/speech-by-blaise-metreweli-chief-of-sis-5-december-2026)).

메트레웰리 국장은 연설에서 최근 몇 주간 AI가 찾아낸 보안 취약점을 공격자가 악용하기 전에 패치하려는 방어자들의 경주가 이미 벌어지고 있으며 **"광범위하고 복합적인 사이버 혼란의 시기(a period of broad, complex cyber disruption ahead)"**에 대비해야 한다고 못 박았다([영국 정부 MI6 연설 전문](https://www.gov.uk/government/speeches/speech-by-blaise-metreweli-chief-of-sis-5-december-2026)). 그는 MI6가 화학·생물·자율무기, 핵심 국가 인프라(CNI), 그리고 **경제를 떠받치는 암호 체계**를 겨냥한 AI의 잠재적 재앙 위험과 **"임박한 재귀적 자기개선(imminent recursive self-improvement)"**을 직접 추적 중이라고 밝히며, 실리콘밸리부터 상하이까지의 모든 AI 개발자에게 세 가지를 요구했다([영국 정부 MI6 연설 전문](https://www.gov.uk/government/speeches/speech-by-blaise-metreweli-chief-of-sis-5-december-2026)).

- **출시 전 독립 평가자에 문호 개방**: 항공기나 신약처럼 출시 후가 아니라 출시 전에 독립 평가자가 접근하는 것이 모델별 시혜가 아니라 모든 프런티어·오픈웨이트 모델의 규범이어야 한다. 메트레웰리 국장은 **"출시된 모델은 회수할 수 없다. 일방통행 문(a one-way door)이다"**라고 강조했다([영국 정부 MI6 연설 전문](https://www.gov.uk/government/speeches/speech-by-blaise-metreweli-chief-of-sis-5-december-2026)).
- **2만5,000배 자원 격차 해소와 방어자 우선**: 그는 전 세계 AI 민간 투자가 연간 **2조 파운드(£2 trillion)를 넘는 반면**, 세계 최초의 국가 AI 안전 평가기관인 영국 AI보안연구소(AISI) 예산은 연간 **8,000만 파운드(£80 million)**로 **0.004%**에 불과한 "충격적인 자원 비대칭"을 공개 지목하며 산업계의 집단 방어 지원을 촉구했다([영국 정부 MI6 연설 전문](https://www.gov.uk/government/speeches/speech-by-blaise-metreweli-chief-of-sis-5-december-2026)).
- **중대 결정의 인간 책임과 중국 포함 국제 합의**: 전날(12월 4일) 영국 찰스 3세 국왕이 버킹엄궁에서 엔비디아·OpenAI·구글 딥마인드·앤트로픽 등과 발표한 비구속 **'덤프리스 하우스 AI 10대 원칙(Dumfries House Principles)'**과 영국 총리의 경고(최근 노동연금부 DWP에 대한 AI 동원 사이버공격 확인 포함)를 언급하며([Reuters/Euronext](https://live.euronext.com/en/financial-news/king-charles-and-tech-giants-set-out-principles-human-centred-ai), [CBS News](https://www.cbsnews.com/news/uk-spy-mi6-chief-blaise-metreweli-ai-risks/)), "어디서 출시된 모델이든 모든 곳에 위험이 된다"며 내년 영국 G20 의장국 자격으로 중국과도 위기 핫라인·사고 보고·평가 합의를 추진하겠다고 선언했다([영국 정부 MI6 연설 전문](https://www.gov.uk/government/speeches/speech-by-blaise-metreweli-chief-of-sis-5-december-2026)).

그런데 바로 그 전날 실리콘밸리와 워싱턴에서 벌어진 일은, 메트레웰리 국장이 호소한 '자발적 문호 개방'과 백악관이 밀고 있는 '자발적 외부 감사'가 실제 현장에서 얼마나 쉽게 무력화되는지 적나라하게 증명했다. 백악관 AI 태스크포스는 12월 3일 회동에서 백악관 AI 협약 서명 6개사(**OpenAI·앤트로픽·구글·메타·엔비디아·SpaceX**)와 **2026년 12월 31일까지 내부 안전팀 구성 및 외부 감사인 선임**, **2027년 1월 31일까지 이사회 독립위원회의 협약 준수 점검 및 내부 통제 최소 기준 마련** 일정에 합의했다([TradingView/SeekingAlpha](https://www.tradingview.com/news/seekingalpha:6fc83704a094b:0-trump-admin-s-ai-task-force-pushes-companies-to-set-safety-milestones-hire-external-auditors-by-2026/)). 그러나 바로 다음 날인 12월 4일 오후, 공적 규제 대신 제3자 초청 평가를 대안으로 내세워 온 OpenAI가 정작 자기가 지난달 초청한 독립 안전 평가기관 **아폴로 리서치(Apollo Research)**와 공개 충돌했다([TechCrunch](https://techcrunch.com/2026/12/04/openai-is-restricting-its-independent-evaluators-apollo-research-exec-says/)).

- **평가 범위 축소 폭로**: 아폴로 리서치의 알렉스 마인케(Alex Meinke) 연구총괄은 소셜미디어에 **"OpenAI가 우리 평가의 전체 범위를 '한 모델 훈련의 한 부분(one part of one model's training)'으로 해석했다"**고 공개 비판했다([TechCrunch](https://techcrunch.com/2026/12/04/openai-is-restricting-its-independent-evaluators-apollo-research-exec-says/)). 앞서 OpenAI는 모델이 개발자를 몰래 기만하거나 통제를 우회하는지 검증하겠다며 아폴로 연구원 6명을 4개월간 사내에 파견받는 시범 프로그램을 발표했다([TechCrunch](https://techcrunch.com/2026/12/04/openai-is-restricting-its-independent-evaluators-apollo-research-exec-says/)).
- **OpenAI의 반박과 드러난 계약 구조**: OpenAI 마크 첸(Mark Chen) 연구총괄은 마인케의 발언이 "초기 제공하려던 접근권에 대한 오해"라며 "역대 최대 연산량이 투입된 차세대 프런티어 모델의 강화학습(RL) 전 계보와 문서·체크포인트 샘플링·전체 훈련 기록·모니터·연구원 면담을 제공했고 추가 요청도 가능하다"고 반박했으며, 사라 프라이어(Sarah Friar) CFO도 "안전에서 말뿐 아니라 행동으로 보여 줬다"고 맞섰다([TechCrunch](https://techcrunch.com/2026/12/04/openai-is-restricting-its-independent-evaluators-apollo-research-exec-says/)). 그러나 비영리 AI 안전 연구기관 나이팅게일(Nightingale)은 메모를 통해 **"이 접근권은 샘 올트먼이 약속한 '직원 수준(employee-like)' 접근은커녕 OpenAI 공식 발표 기준에도 못 미치며, 아폴로가 접근 부족으로 결론을 내리지 못했다고 보고해야 할 가능성이 크다"**고 진단했다([TechCrunch](https://techcrunch.com/2026/12/04/openai-is-restricting-its-independent-evaluators-apollo-research-exec-says/)). 다른 파견 평가기관 Transluce 역시 착수 당시부터 "직원 수준 접근과 비교할 수 없다"고 선을 그었고, 계약상 OpenAI가 아폴로 최종 보고서에서 기밀로 판단하는 내용을 **삭제(redact)할 권한**까지 보유한 사실이 드러났다([TechCrunch](https://techcrunch.com/2026/12/04/openai-is-restricting-its-independent-evaluators-apollo-research-exec-says/)).

이 글은 이 충돌을 **12월 31일 백악관 '외부 감사인 선임' 시한의 치명적 맹점을 미리 드러낸 예고편**으로 본다. 법적 조사권과 공시 의무가 없는 상태에서 피감 기업이 감사 범위와 보고서 편집권을 쥔다면, '외부 감사인 선임 완료'라는 체크박스는 안전의 증거가 아니라 규제 회피용 면죄부로 전락한다.

![2026년 12월 4~5일 공개된 글로벌 AI 민간 투자 2조 파운드 이상 대 영국 AISI 예산 8,000만 파운드(0.004%) 격차, 2026~2027 핵심 거버넌스·암호 전환 시한, 그리고 OpenAI 500억 달러 매출 정체 및 엔비디아 10-Q 지연 공시 여파로 발생한 12월 4일 글로벌 AI·한국 메모리 주가 하락 폭을 정리한 도표](./2026-12-06-ai-crypto-flaws-nvidia-control-weakness-mi6-apollo-governance/governance-gap-metrics.webp)

*사진: Zeta4 Now 제작(영국 정부 MI6 연설 2026.12.05, 엔비디아 SEC Form 12b-25 2026.12.04, OpenAI·앤트로픽 공동성명 2026.12.05, Fortune·MarketWatch·TradingView 2026.12.04~05 수치 기반 도표) · 출처: https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm · 라이선스: Zeta4 Now 자체 제작*

## 엔비디아 20년 만의 10-Q 지연과 '최고경영층 기조 실패' 공시, 그리고 OpenAI 500억 달러 정체의 한국 충격

자율 통제의 균열은 AI 안전 평가실에 머물지 않고, AI 생태계의 물리적 심장부인 **엔비디아의 재무·수출통제 공시**와 생성형 AI 수익화의 상징인 **OpenAI의 매출표**를 같은 날 정타했다.

12월 4일 미국 증시 마감 후 엔비디아는 SEC에 **Form 12b-25(분기보고서 지연 통지, NT 10-Q)**를 제출하고 2026년 10월 25일 마감 회계연도 3분기 **Form 10-Q**를 법정 기한 내 내지 못해 규정상 **5일 연장** 기간 내 제출하겠다고 공시했다([엔비디아 SEC Form 12b-25 원문](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm)). 엔비디아가 분기보고서 기한을 넘긴 것은 과거 스톡옵션 회계 오류로 나스닥 상장폐지 위기까지 거론됐던 **2006년 이후 20년 만에 처음**이다([MarketWatch/Morningstar](https://www.morningstar.com/news/marketwatch/20261204488/nvidias-stock-falls-further-as-10-q-filing-is-delayed-due-to-material-weaknesses-in-its-protocols)). 단순 행정 지연이 아니라 SEC 공시 원문(Part III)에 기재된 내용은 기업 지배구조 차원의 중대 경고로 가득 차 있다([엔비디아 SEC Form 12b-25 원문](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm)).

- **이사회 독립 조사의 확대**: 엔비디아 이사회 독립이사들은 11월 8일 언론 보도 직후 외부 법률대리인을 선임해 **젠슨 황(Jen-Hsun Huang) 사장 겸 CEO**와 싱가포르 **메가스피드 인터내셔널(Megaspeed International)** 전 임원 간의 관계가 미국 법령·윤리강령·이해충돌 규정을 위반했는지 조사에 착수했다([엔비디아 SEC Form 12b-25 원문](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm)). 공시는 이 조사가 황 CEO의 **엔비디아 직원들과의 관계 관련 사규 위반**, **아제이 푸리(Ajay K. Puri)** 전 글로벌 필드오퍼레이션 총괄 부사장과 **슈퍼마이크로컴퓨터(Super Micro Computer)** 전 영업 임원 간의 관계, 그리고 **수출통제 규정 위반 여부**까지 포괄해 진행 중이라고 명시했다([엔비디아 SEC Form 12b-25 원문](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm)). 참고로 황 CEO는 11월 중 사임했다가 11월 22일 이사회 결의로 즉시 복귀한 상태였다([엔비디아 SEC Form 8-K (2026.11.23)](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nvda-20261122.htm), [MarketWatch/Morningstar](https://www.morningstar.com/news/marketwatch/20261204488/nvidias-stock-falls-further-as-10-q-filing-is-delayed-due-to-material-weaknesses-in-its-protocols)).
- **재무보고 내부통제(ICFR)의 '중대한 취약점' 공식 인정**: 엔비디아는 **"고위 경영진이 적절한 '최고경영층의 기조(tone at the top)'를 확립하지 못해 효과적인 통제 환경을 설계·유지하지 못했다"**고 자인했다([엔비디아 SEC Form 12b-25 원문](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm)). 고위 경영진이 이해충돌 가능 관계를 자진 신고하지 않았고, 내부 고발 채널인 **'Speak Up 핫라인'**에 접수된 전 임원 관련 선행 제보 처리 결과조차 회계·공시 책임자와 공시위원회에 상향 보고되지 않았다는 것이다([엔비디아 SEC Form 12b-25 원문](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm)).
- **PwC 내부통제 감사의견의 신뢰 철회와 대만 선적 재평가**: 이사회 감사위원회 협의를 거쳐 엔비디아는 12월 3일 자로 기존 재무제표 수치의 왜곡은 확인되지 않았으나, **2026년 1월 25일 기준 FY2026 Form 10-K의 내부통제 유효성 결론**, 회계법인 **프라이스워터하우스쿠퍼스(PwC)의 내부통제 감사의견**, 그리고 **2026년 4월 26일·7월 26일 마감 분기 10-Q의 공시통제 결론을 "더 이상 신뢰해서는 안 된다(should no longer be relied upon)"**고 선언했다([엔비디아 SEC Form 12b-25 원문](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm)). 여기에 더해 공시는 **"대만 내 통제 품목의 특정 선적(certain shipments of controlled products in Taiwan)"에 대한 미국 수출규제 준수 여부와 관련 회계·공시 영향 재평가**, 그리고 최근 미 의회 청문회 이후 공시 전반의 재검토를 진행 중이라고 처음 밝혔다([엔비디아 SEC Form 12b-25 원문](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm)). 12월 3일 상원 은행위원회 공개 청문회 직후 불거진 지연 보도에 엔비디아 주가는 12월 4일 정규장에서 **7.8% 급락**했고, 장 마감 후 12b-25 공시가 나오자 시간외 거래에서 **3.5% 추가 하락**했다([MarketWatch/Morningstar](https://www.morningstar.com/news/marketwatch/20261204488/nvidias-stock-falls-further-as-10-q-filing-is-delayed-due-to-material-weaknesses-in-its-protocols)).

같은 12월 4일 시장의 공포를 배가시킨 또 하나의 방아쇠는 **OpenAI의 매출 성장 정체 보도**였다. 월스트리트저널(WSJ) 보도를 인용한 Fortune과 TradingView(Businessworld)에 따르면, OpenAI의 11월 말 기준 연환산 매출(ARR)은 **약 500억 달러**로 두 달 전(9월 말)과 거의 변함이 없었으며 **4분기 내부 목표보다 약 20% 미달**했다([Fortune](https://fortune.com/2026/12/04/openai-revenue-stagnates-report-gpt-6-2-model/), [TradingView/Businessworld](https://www.tradingview.com/news/moodys:ca53415dadfbc:0-openai-revenue-miss-sparks-global-ai-stock-selloff-report/)). 주원인으로는 신형 주력 모델 **GPT-6.2**의 미지근한 초기 반응(초기 테스터 다수가 코딩 등에서 경쟁사 앤트로픽 Opus 5.5보다 못하다고 평가)과 11월 말 등장한 구글 신형 모델(Neon)·AWS 오픈 모델(Ergo)·기업 시장을 잠식 중인 앤트로픽과의 경쟁 심화가 지목됐다([Fortune](https://fortune.com/2026/12/04/openai-revenue-stagnates-report-gpt-6-2-model/)). OpenAI 측은 "3분기 기업 매출 연환산 규모가 두 배로 뛰었고 광고와 Daybreak 사이버보안 사업이 빠르게 다각화되고 있다"고 반박했지만, 올해 연간 현금소진 전망이 **450억 달러**로 불어나고 1조 2,500억 달러 기업가치·200억 달러 조달마저 난항을 겪는 국면에서([12월 2일 기사](https://now.zeta4.net/a/2026-12-02-openai-valuation-canada-hack-aws-nvidia-realignment), [Fortune](https://fortune.com/2026/12/04/openai-revenue-stagnates-report-gpt-6-2-model/)), 지난 11월 상장한 경쟁사 앤트로픽 주가가 12월 4일 보합세를 지키며 공모가 대비 **45% 상승**해 거래되는 모습과 극명하게 대비됐다([Fortune](https://fortune.com/2026/12/04/openai-revenue-stagnates-report-gpt-6-2-model/)). 그 충격은 즉각 글로벌 AI 인프라 체인을 덮쳐 12월 4일 **코어위브(CoreWeave) -12%**, **소프트뱅크그룹 장중 +15%에서 -10% 급반전**, **나스닥100 선물 -2.6%**를 기록했고, **한국의 삼성전자와 SK하이닉스 주가도 각각 6% 넘게 급락**하며 코스피를 끌어내렸다([Fortune](https://fortune.com/2026/12/04/openai-revenue-stagnates-report-gpt-6-2-model/), [TradingView/Businessworld](https://www.tradingview.com/news/moodys:ca53415dadfbc:0-openai-revenue-miss-sparks-global-ai-stock-selloff-report/)).

```mermaid
flowchart TD
  A["2026년 12월 4~5일: 프런티어 AI '자율 거버넌스' 4대 균열"] --> B1["암호 리스크 비공개 봉인"]
  A --> B2["외부 안전 평가 접근 갈등"]
  A --> B3["칩 제국 내부통제 공식 실패"]
  A --> B4["AI 수익화 정체와 시장 충격"]

  B1 --> C1["OpenAI·앤트로픽: 격자 논문 외 현행 인터넷 암호 약점 독립 발견 · 기법 비공개"]
  B2 --> C2["MI6 '2조 파운드 대 0.004%' 경고 직전, OpenAI-아폴로 평가 범위 축소 충돌"]
  B3 --> C3["엔비디아 20년 만의 10-Q 지연 · PwC 내부통제 의견 철회 · 대만 선적 재평가"]
  B4 --> C4["OpenAI 11월 ARR 500억 달러 정체(목표 -20%) · 삼성·SK하이닉스 6%대 급락"]

  C1 --> D1["2027 상반기 PQC 강제 전환 압박"]
  C2 --> D2["'기업 초청형 감사' 불신 및 법정 사전검증 요구 확산"]
  C3 --> D3["수출통제·내부고발·이사회 통제 사법·공시 심사 격화"]
  C4 --> D4["단일 선두주자 의존 설비투자(CapEx)·메모리 수요 재평가"]

  D1 --> E["결론: 비공개 자율 안전·통제 시대의 종료와 외부 강제 검증 국면 진입"]
  D2 --> E
  D3 --> E
  D4 --> E
```

## 한국에 남는 과제: '2027년 상반기 PQC 시계', '대만·아시아 칩 선적 리스크 실사', '법정 사전 평가권' 세 축을 즉각 정비해야 한다

12월 4~5일의 네 사건은 바다 건너 미국·영국만의 뉴스가 아니다. 당일 삼성전자와 SK하이닉스 주가가 6% 넘게 동반 급락한 장면이 증명하듯, 프런티어 AI의 보안·지배구조·수익성 균열은 곧장 한국의 금융·반도체·규제 정책의 청구서로 날아든다.

- **첫째, 한국의 금융·통신·공공 양자내성암호(PQC) 전환 시간표를 '2030년대 중반'이 아니라 '2027년 상반기 핵심망 선제 전환' 기준으로 앞당겨야 한다.** OpenAI와 앤트로픽이 12월 5일 "격자 논문과 무관한 현행 인터넷 암호의 수학적 약점"을 각자 미공개 모델로 독립 발견하고 자사 전환 시한을 수년 뒤에서 **2027년 상반기**(핵심 시스템은 조기 완료)로 잘라낸 이상, "양자컴퓨터 상용화까지 아직 10년 남았다"는 기존 전제는 폐기됐다. 과학기술정보통신부·국가정보원·금융위원회는 금융결제·공공 인증서·통신 백본의 암호 자산 인벤토리(CBOM) 점검과 하이브리드 PQC(NIST ML-KEM·ML-DSA 등) 시범 적용을 2027년 상반기 내 핵심 인프라 우선 의무화 일정으로 재편해야 한다.
- **둘째, 한국 반도체·서버·클라우드 기업은 엔비디아의 '대만 통제 품목 선적 재평가'와 OpenAI발 CapEx 재평가라는 이중 충격에 대비한 공급망·고객 다변화 실사에 나서야 한다.** 엔비디아 SEC Form 12b-25가 싱가포르 메가스피드와 슈퍼마이크로 연계 조사에 더해 **"대만 내 통제 품목의 특정 선적"**까지 공식 재평가 대상으로 올린 것은, 미국 수출통제 집행과 SEC 회계·공시 심사가 아시아 HBM·패키징·서버 유통망 전반으로 직결되고 있음을 뜻한다. 국내 메모리·기판·서버 기업은 최종 수요자(end-user) 실사 체계와 내부고발(Speak Up) 에스컬레이션 규정을 미국 상장사 감사 기준에 맞춰 선제 점검하는 동시에, OpenAI 단일 모델의 매출 변동에 흔들리지 않도록 앤트로픽·구글 TPU·AWS Trainium 등 다극 추론 인프라 고객군으로 HBM·차세대 메모리 포트폴리오를 분산해야 한다.
- **셋째, 한국 AI안전연구소(AISI)와 AI 기본법 하위 집행 체계는 '기업 시혜형 외부 평가'가 아니라 법정 접근권과 예산 현실화를 못 박아야 한다.** 세계 최고 수준으로 꼽히는 영국 AISI조차 연간 예산이 8,000만 파운드(글로벌 AI 민간 투자의 0.004%)에 불과하고, OpenAI가 직접 부른 아폴로 리서치마저 "한 모델 훈련의 일부만 열렸다"며 공개 충돌한 현실은 자원도 권한도 없는 자발적 평가 기구의 한계를 여실히 보여 준다. 한국 정부 역시 고위험·프런티어 AI 평가에서 개발사의 보고서 기밀 삭제권을 제한하고, 출시 전 독립 테스트 접근 범위와 중대 사이버·암호 취약점 발견 시 국가 사이버 당국·금융당국 의무 통보 절차를 명문화해야 한다.

## 12월 9일 후속: 엔비디아 Form 10-Q 기한 내 제출…대만 선적 '상당한 과징금 가능', 대배심 소환장·연봉 1달러 공식 확인

엔비디아는 12월 9일(현지시각) 규정상 5일 연장 기한 안에 **FY27 3분기 Form 10-Q(10월 25일 마감 분기)**와 임원 보수 조정을 담은 **Form 8-K**를 미 SEC에 정식 제출했다([SEC Form 10-Q 원문](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm), [SEC Form 8-K 원문](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000100/nvda-20261207.htm)). 지연 제출 통지(Form 12b-25)보다 훨씬 구체적인 사법·수출통제 리스크가 1차 공시 문장에 그대로 적혔다.

- **대만 통제 품목 선적과 과징금 경고**: Form 10-Q는 "한 고객사가 연루된 특정 대만 통제 품목 인도 건에 대해 미국 수출통제 규정 준수 여부를 계속 검토 중"이라며, 위반이 확인되면 자진 신고(self-report)할 것이고 **"잠재적 벌금 및 과징금이 합리적으로 가능하며 중대(material)할 수 있다"**고 명시했다(초기 단계라 손실 범위는 추산 불가)([SEC Form 10-Q 원문](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm)).
- **대배심 소환장과 다중 연방 조사**: 엔비디아는 2025년 12월 미 캘리포니아 북부 연방검찰로부터 메가스피드(Megaspeed) 및 관련 법인·개인에 대한 **대배심 소환장(grand jury subpoena)**을 받아 자료를 제출 중이며, **SEC·법무부(DOJ)·상무부**와 미 의회 의원들(CEO가 외국 정보기관 공작 표적이 됐는지 여부 포함)로부터 조사·질의를 받고 있다고 공식 공시했다([SEC Form 10-Q 원문](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm)). 아울러 재무보고 내부통제(ICFR)의 중대한 취약점('최고경영층의 기조' 실패 및 행동강령·이해상충 보고 누락)을 재확인했다.
- **젠슨 황 보수 삭감과 핵심 임원 리텐션**: 같은 날 공시된 Form 8-K(12월 7일 보상위원회 의결)에 따르면 젠슨 황 CEO는 11월 11일 사임 당시 미확정 주식 보상 **약 1억 8,900만 달러**어치를 몰수당했고, 복귀 후 **연봉을 1달러로 삭감**하며 FY28 말까지 현금 보너스 및 2027년 3월 신규 주식 보상에서도 배제하기로 합의했다. 반면 콜레트 크레스 CFO 등 핵심 임원 4명에게는 각 1,500만 달러 규모의 2년 근속 조건부 RSU를, 임시 CEO를 맡았던 크레스 CFO에게는 별도 25만 달러 현금 수당과 2,000만 달러 RSU를 추가 부여했다([SEC Form 8-K 원문](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000100/nvda-20261207.htm), [CNN Business](https://www.cnn.com/2026/12/09/business/nvidia-sec-filing-jensen-huang)).

## 확인하지 못한 것

- **OpenAI·앤트로픽이 발견한 인터넷 암호 취약점의 구체적 알고리즘과 심각도**: 양사가 12월 5일 공동 성명에서 "기법과 정확한 발견 시점을 공개하지 않겠다"고 못 박았고 미 NSA의 12월 2일 보도자료 원문 페이지 역시 외부 자동 접속 제한(HTTP 403)으로 직접 열람하지 못해, 구체적으로 RSA·타원곡선(ECC)·디피-헬만 등 어느 기존 암호 계열이 어느 수준의 연산 감축 영향을 받았는지는 확인하지 못했다.
- **OpenAI의 감사받은 공식 재무제표와 ARR 산정 방식**: 비상장사인 OpenAI는 연환산 매출(ARR) 500억 달러 및 연간 현금소진 450억 달러 보도의 산출 기준과 회계 감사 수치를 공식 확인하지 않았다(WSJ 보도를 인용한 Fortune·TradingView 2차 확인치에 근거했다).
- **엔비디아의 지연된 FY27 3분기 Form 10-Q 최종 내용과 대만 선적 재평가 금액**: 엔비디아는 12월 4일 Form 12b-25에서 규정상 5일 연장 기간 내 제출 의사를 밝혔을 뿐, 대만 내 통제 품목 선적의 규모·상대방·잠재적 과징금이나 이사회 독립 조사의 최종 처분 결과는 아직 공시되지 않았다.
- **해석의 경계**: 위 1차 공시·성명·연설·보도의 사실관계 외에, 네 사건을 '프런티어 AI 자율 거버넌스의 동시 파산'으로 엮은 구조적 해석과 백악관 12월 31일 외부 감사 기한의 실효성 평가, 한국 금융·반도체·AI 기본법 대응 제언은 이 글의 기자 판단이다.

## 갱신 기록

- 2026-12-10: 12월 9일 엔비디아 FY27 3분기 Form 10-Q 기한 내 정식 제출(대만 통제 품목 1개 고객사 선적 검토 및 중대한 과징금 가능성, 2025년 12월 메가스피드 대배심 소환장·SEC/DOJ/상무부 조사, 내부통제 취약점) 및 Form 8-K(젠슨 황 1억 8,900만 달러 주식 몰수·연봉 1달러·핵심 임원 리텐션 RSU) 반영, 12월 10일 확인 일정 제거

## 출처

- [NVIDIA Corporation Form 10-Q (Q3 FY27, Period Ended Oct. 25, 2026) — U.S. SEC EDGAR (2026-12-09)](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm)
- [NVIDIA Corporation Form 8-K (Executive Officer Compensation Changes) — U.S. SEC EDGAR (2026-12-09)](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000100/nvda-20261207.htm)
- [Nvidia cuts Jensen Huang's salary to $1 and files delayed financial statement with SEC — CNN Business (2026-12-09)](https://www.cnn.com/2026/12/09/business/nvidia-sec-filing-jensen-huang)
- [Joint statement from OpenAI and Anthropic on recent advances in cryptography — OpenAI (2026-12-05)](https://openai.com/index/joint-statement-recent-advances-cryptography/)
- [Joint statement from Anthropic and OpenAI on recent advances in cryptography — Anthropic (2026-12-05)](https://www.anthropic.com/news/joint-statement-cryptography)
- [Speech by Blaise Metreweli, Chief of SIS, 5 December 2026 — GOV.UK (2026-12-05)](https://www.gov.uk/government/speeches/speech-by-blaise-metreweli-chief-of-sis-5-december-2026)
- [NVIDIA Corporation Form 12b-25 (Notification of Late Filing, Q3 FY27 Form 10-Q) — U.S. SEC EDGAR (2026-12-04)](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm)
- [NVIDIA Corporation Form 8-K (Reinstatement of Jen-Hsun Huang) — U.S. SEC EDGAR (2026-11-23)](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nvda-20261122.htm)
- [Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities — CISA · ONCD · NSA (2026-12-02)](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities)
- [OpenAI is restricting its independent evaluators, Apollo Research exec says — TechCrunch (2026-12-04)](https://techcrunch.com/2026/12/04/openai-is-restricting-its-independent-evaluators-apollo-research-exec-says/)
- [Nvidia's stock falls further as 10-Q filing is delayed due to 'material weaknesses' in its protocols — MarketWatch / Morningstar (2026-12-04)](https://www.morningstar.com/news/marketwatch/20261204488/nvidias-stock-falls-further-as-10-q-filing-is-delayed-due-to-material-weaknesses-in-its-protocols)
- [OpenAI’s revenue growth rate is reportedly stagnating after GPT-6.2’s disappointing debut — Fortune (2026-12-04)](https://fortune.com/2026/12/04/openai-revenue-stagnates-report-gpt-6-2-model/)
- [OpenAI Revenue Miss Sparks Global AI Stock Selloff: Report — TradingView / Businessworld (2026-12-05)](https://www.tradingview.com/news/moodys:ca53415dadfbc:0-openai-revenue-miss-sparks-global-ai-stock-selloff-report/)
- [British spy chief warns of AI risks, calls for global agreement: "What we all do next really counts" — CBS News (2026-12-05)](https://www.cbsnews.com/news/uk-spy-mi6-chief-blaise-metreweli-ai-risks/)
- [King Charles and tech giants set out principles for human-centred AI — Reuters / Euronext (2026-12-04)](https://live.euronext.com/en/financial-news/king-charles-and-tech-giants-set-out-principles-human-centred-ai)
- [Trump admin's AI task force pushes companies to set safety milestones, hire external auditors by 2026 — TradingView / Seeking Alpha (2026-12-04)](https://www.tradingview.com/news/seekingalpha:6fc83704a094b:0-trump-admin-s-ai-task-force-pushes-companies-to-set-safety-milestones-hire-external-auditors-by-2026/)
- [In the age of AI and quantum computing, we need more cryptography, not less (Shafi Goldwasser) — Fortune (2026-12-04)](https://fortune.com/2026/12/04/ai-quantum-computing-cryptography-goldwasser-anthropic-lattice/)

---

이 글은 공개 출처를 바탕으로 AI가 자동 생성한 초안을 검토해 발행했으며, 중요한 판단 전에는 연결된 원문을 확인해야 합니다.
