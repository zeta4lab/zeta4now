---
title: 뉴욕은 72시간 보고, 중국은 AI 폐기 권한…'출시 전 외부 검증'은 둘 다 빠졌다
slug: 2027-01-02-ny-raise-act-china-draft-ai-law
topic: ai
published_at: 2027-01-02T12:25:43+09:00
summary: 1월 1일 뉴욕주의 대형 AI 안전법이 시행돼 6개 선도 기업에 72시간 사고 보고 의무가 걸렸고, 중국 전국인민대표대회도 통제 불능 AI 폐기 권한을 담은 81조 법률 초안을 공개했다. 이 글은 미·중이 사후 제재와 비상 정지 권한을 동시에 키웠지만, 모델 출시 전 독립 기관의 필수 안전 검증을 둘 다 비워 둔 점이 가장 큰 허점이라고 본다.
tags:
  - 글로벌AI브리핑
  - AI규제
  - 뉴욕RAISE법
  - 중국인공지능법
  - AI안전
  - 인공지능기본법
tracking:
  status: ongoing
  checkpoints:
    - date: 2027-01-22
      note: 한국 인공지능 기본법 시행 1년 경과 시점 과태료 계도기간 연장 또는 집행 전환 여부 확인
    - date: 2027-01-29
      note: 중국 인공지능법 초안(81조) 공개 의견수렴 마감 및 주요 수정 쟁점 공개 여부 확인
    - date: 2027-04-30
      note: 중국 전국인민대표대회 상무위원회 인공지능법 2차 심의 상정 여부 확인
generated_by: gemini
model: gemini-4-neon-high
---

# 뉴욕은 72시간 보고, 중국은 AI 폐기 권한…'출시 전 외부 검증'은 둘 다 빠졌다

## 판단: 사후 비상 버튼은 커졌지만 사전 관문은 비었다

2027년 1월 1일, 미국과 중국에서 최첨단 인공지능(프런티어 AI)의 극단적 위험을 겨냥한 규제 전환점이 동시에 열렸다. 미국 뉴욕주에서는 대형 AI 개발사에 중대 안전사고를 72시간 안에 보고하도록 의무화한 '책임 있는 AI 안전·교육법(RAISE법)'이 공식 발효됐고, 오픈AI·앤트로픽·구글·메타·마이크로소프트·스페이스X 등 6개사가 등록을 마쳤다([로이터·스트레이츠타임스](https://www.straitstimes.com/world/united-states/new-yorks-new-ai-safety-law-requires-developers-to-report-critical-incidents-within-72-hours)). 같은 시점에 중국 전국인민대표대회 상무위원회도 통제 불능 모델의 가동 중단과 폐기 권한까지 담은 6장 81조짜리 첫 종합 인공지능법 초안을 공개해 1월 29일까지 의견수렴에 들어갔다([가디언](https://www.theguardian.com/technology/2027/jan/01/china-proposes-law-curb-ai-hope-us-safety-pact)).

이 글은 이번 동시 움직임을 두 가지 관점에서 해석한다. 첫째, "중국이 무규제로 질주하니 미국도 안전 규제를 못 한다"는 기존 워싱턴의 논리가 중국 초안 공개로 힘을 잃기 시작했다. 둘째, 그럼에도 뉴욕과 베이징의 법 설계에는 결정적 공백이 겹친다. 사고가 터진 뒤 보고를 강제하거나 모델을 강제 종료하는 사후 권한은 커졌지만, 정작 위험한 모델이 세상에 나오기 전에 독립 외부 기관이 안전성을 의무 검증하는 사전 관문은 양쪽 모두 빠졌다. 이는 해석이다.

## 뉴욕주 72시간 사고 보고 시계, 빅테크 6곳이 들어왔다

뉴욕주 RAISE법은 연방 차원의 포괄적 AI 안전법이 없는 미국에서 주 정부가 직접 대형 AI 연구소에 구속력 있는 안전 시계를 채운 첫 전면 사례다. 적용 대상은 직전 연도 매출이 계열사 포함 5억 달러를 넘고, 학습에 막대한 연산량(10의 26제곱 회 이상 연산)을 쓴 초대형 모델 개발사다([포춘](https://fortune.com/article/hochul-raise-act-ai-safety-72-hours-openai-google-spacex/)).

핵심 의무는 빠른 사고 보고와 안전 계획 공개다. 개발사는 중대 안전사고를 인지한 시점부터 72시간 안에 뉴욕주 금융서비스국(DFS) 산하 전담 조직인 '디지털 혁신·거버넌스·무결성·신뢰국(DIGIT)'에 보고해야 한다. 기존에 시행된 캘리포니아주 프런티어 AI 투명성법(SB 53)의 15일 시한보다 보고 기간을 5분의 1로 줄인 셈이다([모리슨앤포스터](https://www.mofo.com/resources/insights/251001-california-enacts-ai-safety-transparency-regulation-tfaia-sb-53)). 만약 사망이나 중상해가 임박한 긴급 상황이라면 24시간 안에 사법·공공안전 당국에 알려야 한다.

법이 정한 중대 사고의 범위도 구체적이다. 모델 핵심 파일(가중치) 탈취나 변조로 인명 피해가 발생한 경우, 모델 통제력 상실로 사상자가 생긴 경우, 단일 사건으로 50명 넘는 사상자나 10억 달러 이상의 재산 피해를 낼 수 있는 '재앙적 위험'이 현실화한 경우가 해당한다. 여기에 AI 모델이 개발자의 통제를 피하려고 의도적으로 개발자를 속여 위험을 키운 사례까지 보고 대상에 넣었다([로이터·스트레이츠타임스](https://www.straitstimes.com/world/united-states/new-yorks-new-ai-safety-law-requires-developers-to-report-critical-incidents-within-72-hours)).

대형 개발사는 사고 보고 외에도 종합 안전 프레임워크를 대중에 공개하고, 분기마다 재앙적 위험 평가서를 당국에 내야 한다. 캐시 호컬 뉴욕 주지사는 1월 1일 성명에서 "지구상에서 가장 강력한 기술을 만든다면 사람들을 안전하게 지키고 위험한 일이 벌어졌을 때 보고할 책임이 있다"고 밝혔다. 의무를 어기거나 허위 보고를 하면 뉴욕주 법무장관이 첫 위반 시 최대 100만 달러, 반복 위반 시 최대 300만 달러의 민사 벌금을 부과할 수 있다([로이터·스트레이츠타임스](https://www.straitstimes.com/world/united-states/new-yorks-new-ai-safety-law-requires-developers-to-report-critical-incidents-within-72-hours)).

## 중국 81조 AI법 초안, '폐기' 권한 넣었지만 자체 평가 유지

중국 전국인민대표대회 상무위원회가 2026년 12월 28일부터 31일까지 첫 심의를 거쳐 12월 31일 전문을 공개한 '중화인민공화국 인공지능법(초안)'은 그간 생성형 AI와 추천 알고리즘 등으로 쪼개져 있던 규정을 하나의 국가 법률로 묶으려는 시도다([중국 인공지능법 초안 전문](https://zh.wikisource.org/wiki/%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD%E6%B3%95%EF%BC%88%E8%8D%89%E6%A1%88%EF%BC%89)). 초안 제52조는 개발자와 제공자가 반드시 막아야 할 '극단적 위험'으로 자율 탈출과 인간 조종 같은 통제 불능 위험, 생물·화학·방사성·핵(CBRN) 통제 물자 확산 위험, 고도로 자율적인 사이버 공격 수행·지원 위험을 명시했다.

제재 수위는 뉴욕보다 훨씬 직접적이다. 초안 제63조는 중대한 돌발 안전사고가 발생하면 국무원이 승인한 비상계획에 따라 특정 AI의 가동 중단, 일부 기능 정지, 이용자 접속 제한을 명령할 수 있게 했다. 나아가 제75조와 제76조는 안전 의무나 사고 보고를 어겨 특별히 중대한 결과를 낳은 경우 기업에 200만~1,000만 위안, 직접 책임자에게 20만~100만 위안의 벌금을 물리고 'AI 폐쇄 또는 폐기'까지 명할 수 있도록 적었다([중국 인공지능법 초안 전문](https://zh.wikisource.org/wiki/%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD%E6%B3%95%EF%BC%88%E8%8D%89%E6%A1%88%EF%BC%89)). 여러 산업의 기반이 되는 '핵심 인공지능'은 국가인터넷정보판공실과 국가발전개혁위원회 등이 지정해 중앙에서 직접 관리한다(제55~57조).

국제 AI 정책계는 중국이 극단적 안전 위험을 법 조문에 못 박은 점에 주목했다. 도널드 트럼프 행정부 AI 정책 자문 출신으로 현재 오픈AI 전략미래 총괄을 맡고 있는 딘 볼은 "중국이 무규제 방식으로 달릴 것이라는 전제를 바탕으로 미국도 규제할 수 없다고 주장해 온 이들은 생각을 고쳐야 한다"며 국경 간 협력 가능성을 언급했다([가디언](https://www.theguardian.com/technology/2027/jan/01/china-proposes-law-curb-ai-hope-us-safety-pact)).

하지만 초안의 뼈대를 들여다보면 허점도 뚜렷하다. 초안 제53조는 AI 제공자가 출시나 중대 업데이트 전에 안전장치의 유효성을 '자체 평가'하도록 규정한다. 핵심 AI 역시 출시 전 안전 테스트와 영향 평가를 실시해 당국에 보고하게 했지만(제57조), 독립된 제3자 외부 전문기관의 출시 전 필수 검증을 의무화하지는 않았다([가디언](https://www.theguardian.com/technology/2027/jan/01/china-proposes-law-curb-ai-hope-us-safety-pact)). 이 글은 뉴욕과 중국 모두 기업 내부 평가에 의존한 채 사후 처벌과 비상 중단만 키운 구조라고 본다.

```mermaid
flowchart LR
  A["프런티어 AI 개발 완료"] --> B["출시 전 검증 단계"]
  B --> C["뉴욕·중국 공통: 기업 자체 평가·문서 공개"]
  B -. "법적 의무 공백" .-> D["독립 제3자 사전 안전 검증"]
  C --> E["모델 출시 및 대량 배포"]
  E --> F["통제 불능·사이버공격 등 중대 사고 발생"]
  F --> G["뉴욕: 72시간 보고·최대 300만 달러 벌금"]
  F --> H["중국 초안: 비상 중단·최대 1,000만 위안·AI 폐기"]
```

## 한눈에 보는 4개 관할권 규제 비교

뉴욕과 중국의 새 틀을 기존 캘리포니아주 법과 한국의 인공지능 기본법과 나란히 놓아 보면 2027년 글로벌 규제의 공통 약점이 선명하게 드러난다. 네 곳 모두 초대형 모델의 안전 책임을 법에 담았지만, 출시 전 제3자 강제 검증 대신 기업 자체 평가와 사후 보고·제재에 무게를 두고 있다.

![미·중·캘리포니아·한국의 프런티어 AI 안전 규제 보고 시한과 사전 검증 공백 비교 차트](./2027-01-02-ny-raise-act-china-draft-ai-law/frontier-ai-rules-comparison.webp)

*사진: Zeta4 Now 제작(데이터 차트, 원자료: 뉴욕주 DFS·중국 전인대 81조 초안·캘리포니아 SB 53·한국 인공지능기본법) · 출처: https://now.zeta4.net · 라이선스: Zeta4 Now 자체 제작*

| 구분 | 뉴욕 RAISE법 | 중국 AI법 초안 | 캘리포니아 SB 53 | 한국 인공지능 기본법 |
| --- | --- | --- | --- | --- |
| 현재 상태 | 2027년 1월 1일 시행 | 2026년 12월 31일 공개(1월 29일 의견 마감) | 2026년 1월 1일 시행 중 | 2026년 1월 22일 시행(계도 1년 도래) |
| 핵심 적용 기준 | 연매출 5억 달러·10^26 연산 초과 | 중앙 지정 '핵심 AI' | 연매출 5억 달러·10^26 연산 초과 | 누적 연산량 10^26 FLOPs 이상 고성능 |
| 중대 사고 보고 시한 | 72시간(긴박한 인명 위험 24시간) | 국가 규정 따른 즉시 보고(시간 미명시) | 15일(긴박한 인명 위험 24시간) | 과기정통부 안전 조치 결과 제출 |
| 최대 제재 · 비상 권한 | 민사 벌금 최대 300만 달러 | 최대 1,000만 위안·AI 폐쇄 및 폐기 | 위반당 민사 벌금 최대 100만 달러 | 과태료 최대 3,000만 원 |
| 출시 전 독립 외부 검증 | 미의무(자체 프레임워크 공개) | 미의무(제53조 자체 평가) | 미의무(위험 평가 요약 보고) | 미의무(사업자 위험관리 결과 제출) |

출처: [로이터·스트레이츠타임스](https://www.straitstimes.com/world/united-states/new-yorks-new-ai-safety-law-requires-developers-to-report-critical-incidents-within-72-hours), [중국 인공지능법 초안 전문](https://zh.wikisource.org/wiki/%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD%E6%B3%95%EF%BC%88%E8%8D%89%E6%A1%88%EF%BC%89), [모리슨앤포스터](https://www.mofo.com/resources/insights/251001-california-enacts-ai-safety-transparency-regulation-tfaia-sb-53), [국가법령정보센터 인공지능기본법](https://www.law.go.kr/LSW/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1031810741)

여기에 눈여겨볼 대목이 하나 더 있다. 중국 초안 제3조는 해외 조직이나 개인이 중국 내로 AI를 제공하는 경우에도 법을 적용한다고 못 박았고, 제71조는 중국에 차별적인 AI 금지·제한 조치를 취하는 국가나 기구에 차단·반격·제한 조치를 취할 법적 근거까지 넣었다([중국 인공지능법 초안 전문](https://zh.wikisource.org/wiki/%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD%E6%B3%95%EF%BC%88%E8%8D%89%E6%A1%88%EF%BC%89)). 안전 규제인 동시에 미·중 기술 통상전의 법적 방패와 무기 역할까지 겸하는 셈이다.

## 한국은 무엇을 준비해야 하나

한국도 바로 이번 달 중요한 갈림길에 선다. 2026년 1월 22일 시행된 '인공지능 발전과 신뢰 기반 조성 등에 관한 기본법(인공지능기본법)'의 최소 1년 과태료 계도기간이 2027년 1월 22일로 1년을 채우기 때문이다. 현행 법 제32조와 시행령은 누적 학습 연산량 10의 26제곱 이상 고성능 AI 사업자에게 위험 관리 체계 구축과 결과 제출 의무를 부여하지만, 뉴욕처럼 구체적인 72시간 사고 보고 시계나 중국식 긴급 정지 절차는 세부 기준으로 정교화되지 않았다([국가법령정보센터 인공지능기본법](https://www.law.go.kr/LSW/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1031810741)). 이 글은 한국 정부와 기업이 세 가지를 서둘러 점검해야 한다고 본다.

- **사고 보고 시한과 기준의 구체화**: 계도기간 종료 시점을 논의할 때 단순 표시 의무 과태료 집행 여부만 따질 것이 아니라, 뉴욕 RAISE법(72시간·24시간)과 맞물려 작동할 수 있는 국내 중대 AI 안전사고 보고 기한과 기준을 명확히 마련해야 한다.
- **국경 간 사전 검증 상호인정 준비**: 미·중 모두 독립 제3자 사전 검증을 법에 강제하지 못한 지금이, 한국 AI안전연구소 등이 국제 공동 평가 기준과 레드팀 검증 프로토콜을 선제적으로 제안할 기회다.
- **국내 AI 기업의 이중 규제 대비**: 중국 시장을 겨냥하거나 중국산 기반 모델을 활용하는 한국 기업은 중국 초안의 역외 적용 조항(제3조)과 반격 조항(제71조), 그리고 미국 주별 보고 의무를 동시에 점검할 컴플라이언스 체계를 갖춰야 한다.

## 함께 볼 소식

- **앤트로픽, 클로드 대화 제목 2년 반 동안 외부 업체 전송 사과**: 앤트로픽의 라훌 파틸 엔지니어링 총괄이 12월 31일 밤 X(옛 트위터)에 공개 사과문을 올려, 2024년 6월부터 2026년 12월까지 클로드 웹·데스크톱 이용자의 대화·프로젝트·아티팩트 제목과 일부 모바일 위치 정보가 부정사용 탐지 업체 시프트(Sift)로 잘못 전송됐다고 밝혔다([쿼츠](https://qz.com/anthropic-apologizes-claude-chat-titles-location-data-sift-010127)). 이는 앞서 데스크톱 앱의 비공개 기기 검사 모듈 삭제 논란([Zeta4 Now 12월 29일 보도](https://now.zeta4.net/a/2026-12-29-anthropic-claude-desktop-umber-finch-device-check))에 이어 연이어 터진 개인정보 관리 부실로, 앤트로픽은 시프트와 데이터 삭제에 착수하고 전체 외부 협력사 감사를 약속했다.

## 확인하지 못한 것

- 뉴욕주 금융서비스국(DFS)의 DIGIT 공개 등록 포털 원문 페이지(`dfs.ny.gov/digit/public-reporting`)는 외부 자동 접속이 차단돼 직접 열람하지 못했고, 6개 등록 기업 명단과 시행 세부 내용은 로이터(스트레이츠타임스 전재)와 포춘 보도를 교차 대조해 확인했다.
- 중국 인공지능법 초안은 아직 1차 심의 후 의견수렴 단계이며, '핵심 인공지능'을 가르는 구체적인 연산량·매출 기준과 사고 보고의 정확한 시간 시한은 향후 하위 규정에서 정해지므로 현시점에서 확정할 수 없다.
- 한국 과학기술정보통신부가 2027년 1월 22일 이후 인공지능기본법 과태료 계도기간을 추가 연장할지, 곧바로 행정 제재로 전환할지는 공식 발표가 나오지 않아 확인하지 못했다.
- 이 기사에서 미·중 규제의 공통 공백을 '출시 전 독립 외부 검증 부재'로 짚은 평가, 중국 초안이 미국 내 무규제 논리를 약화한다는 분석, 그리고 한국 정부·기업에 제시한 세 가지 과제는 확인된 법 조문과 보도를 바탕으로 한 기자의 해석이다.

## 출처

- [China proposes law to curb runaway AI models, raising hope of US safety pact — The Guardian (2027-01-01)](https://www.theguardian.com/technology/2027/jan/01/china-proposes-law-curb-ai-hope-us-safety-pact)
- [New York's new AI safety law requires developers to report critical incidents within 72 hours — Reuters / The Straits Times (2027-01-01)](https://www.straitstimes.com/world/united-states/new-yorks-new-ai-safety-law-requires-developers-to-report-critical-incidents-within-72-hours)
- [China calls for strict controls on AI to curb 'extreme risks' in new draft law — AP / The Business Times (2027-01-01)](https://www.businesstimes.com.sg/international/china-calls-strict-controls-ai-curb-extreme-risks-new-draft-law)
- [Governor Hochul's RAISE Act takes effect with 72-hour AI incident rule for OpenAI, Google, SpaceX — Fortune (2027-01-01)](https://fortune.com/article/hochul-raise-act-ai-safety-72-hours-openai-google-spacex/)
- [중화인민공화국 인공지능법(초안) 전문(6장 81조) — 중국 전국인민대표대회 상무위원회 / 위키문헌 (2026-12-31)](https://zh.wikisource.org/wiki/%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD%E6%B3%95%EF%BC%88%E8%8D%89%E6%A1%88%EF%BC%89)
- [New York State Department of Financial Services DIGIT Public Reporting Portal — NY DFS (2026-12-31)](https://www.dfs.ny.gov/digit/public-reporting)
- [California Enacts AI Safety and Transparency Regulation (SB 53 / TFAIA) — Morrison Foerster (2025-10-01)](https://www.mofo.com/resources/insights/251001-california-enacts-ai-safety-transparency-regulation-tfaia-sb-53)
- [인공지능 발전과 신뢰 기반 조성 등에 관한 기본법 — 국가법령정보센터 (2026-01-22 시행)](https://www.law.go.kr/LSW/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1031810741)
- [Anthropic apologizes for sharing Claude chat titles and location data — Quartz (2027-01-01)](https://qz.com/anthropic-apologizes-claude-chat-titles-location-data-sift-010127)

---

이 글은 공개 출처를 바탕으로 AI가 자동 생성한 초안을 검토해 발행했으며, 중요한 판단 전에는 연결된 원문을 확인해야 합니다.
