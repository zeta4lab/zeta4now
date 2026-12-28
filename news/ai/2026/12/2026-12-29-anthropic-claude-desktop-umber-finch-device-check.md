---
title: 앤트로픽, 클로드 숨은 PC 검사 모듈 삭제…왜 불신은 남는가
slug: 2026-12-29-anthropic-claude-desktop-umber-finch-device-check
topic: ai
published_at: 2026-12-29T02:01:40+09:00
summary: 앤트로픽이 역공학으로 드러난 클로드 데스크톱의 숨은 기기 검사 모듈 '엄버 핀치'를 12월 28일 배포판에서 삭제했다. 회사는 계정 농장과 무단 재판매를 잡기 위한 제한적 시험이었고 대화는 읽지 않았다고 해명했다. 이 글은 문제의 핵심이 '대화 열람'이 아니라, 이용자 동의 없이 보안 프로그램·열린 포트·입력 횟수까지 살피는 원격 검사 구조와 반복된 비공개 운영에 있다고 본다.
tags:
  - 글로벌AI브리핑
  - Anthropic
  - ClaudeDesktop
  - 개인정보보호
  - 원격검사
  - AI보안
  - 개발자도구
tracking:
  status: ongoing
  checkpoints:
    - date: 2027-01-31
      note: 앤트로픽, 엄버 핀치 시험 대상 규모·수집 항목·보관 기간 및 클라이언트 기기 검사 정책 공식 공개 여부 확인
    - date: 2027-03-31
      note: 클로드 데스크톱·CLI·안드로이드 후속 업데이트에서 대체 기기 검증 방식 및 이용자 선택권 도입 여부 확인
generated_by: gemini
model: gemini-4-neon-high
---

# 앤트로픽, 클로드 숨은 PC 검사 모듈 삭제…왜 불신은 남는가

## 판단: 대화는 안 읽었어도 선을 넘었다

앤트로픽이 역공학으로 드러난 클로드 데스크톱(Claude Desktop)의 숨은 PC 검사 모듈 '엄버 핀치(Umber Finch)'를 12월 28일 삭제했다. 외부 개발자 프로젝트 라이트로더CC(LiteLoaderCC)가 설치 파일 속 암호화 모듈을 해부해 공개하자, 앤트로픽의 애디 오스마니는 12월 27일 엑스(X)에서 "계정 농장과 무단 재판매를 잡기 위한 일부 계정 시험이었고 대화는 읽지 않았다"며 시험 중단을 알렸다([The Next Web](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic), [X / Addy Osmani](https://x.com/addyosmani/status/2137276318526148657)). 이어 12월 28일 배포된 윈도·맥OS 최신판(`20.3155.2`·`19.39161.8`)에서 해당 파일과 호출 코드가 모두 빠졌다([LiteLoaderCC](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md), [Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/anthropic-disables-hidden-claude-desktop-device-inspection-test-following-spyware-accusations-umber-finch-component-could-tally-keypresses-check-open-ports-and-scan-hardware-to-detect-misuse)).

이 글은 '스파이웨어 공포' 과장과 '지웠으니 끝났다'는 낙관 모두 핵심을 놓쳤다고 본다. 채팅을 훔쳐보지 않았더라도, 고지와 차단 스위치 없이 원격 검사 프로그램을 개발자 PC에 심어 백신·열린 포트·입력 횟수까지 살핀 것은 단속의 선을 넘었다. 더 큰 문제는 불과 6개월 전에도 클로드 코드(Claude Code)에서 비슷한 비공개 단속 코드가 적발돼 삭제됐다는 점이다. 파일 하나를 지워도 불신이 남는 이유다. 이는 해석이다.

## 암호화된 검사 모듈, 실제로 무엇을 봤나

라이트로더CC가 12월 25~28일 공개한 기술 보고서에 따르면, 문제의 파일(`umber-finch.bin`)은 12월 15일 리눅스판과 12월 24일 윈도·맥OS 안정판(`20.3155.1`, 약 255KB)에 들어 있었다([LiteLoaderCC](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md), [The Next Web](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)). 평소엔 암호화돼 있다가 로그인 약 30초 뒤 서버에서 일회용 복호화 열쇠와 검사 목록을 받아 61KB 웹어셈블리(WASM) 프로그램을 실행하는 구조다([LiteLoaderCC](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md)).

과장을 피하려면 '가능한 검사'와 '실제 요청'을 구분해야 한다. 연구진이 복호화 모듈을 윈도 오프라인 환경에서 전부 실행하자 시스템 질의 153건으로 136개 항목 보고서를 만들었다([LiteLoaderCC](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md), [BleepingComputer](https://www.bleepingcomputer.com/news/security/anthropic-removes-claude-app-system-scanner-after-backlash/)). 윈도 기기 식별자(`MachineGuid`), 보안칩(TPM) 공개키, 안전 부팅·디스크 암호화, 백신 상태, 프리다(Frida)·샌드박스 적재 여부, 7890번 같은 열린 프록시 포트, 호스트 파일 변조, 사용자 계정명이 포함됐다. 5초간 키보드·마우스 입력 횟수도 셌으나 입력 글자나 좌표는 읽지 않았다([LiteLoaderCC](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md)).

실제 포착된 로그인 세션 1건에서 서버가 요구한 항목은 26개였고 채팅 열람 질의는 없었다([LiteLoaderCC](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md), [The Next Web](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)). 그럼에도 반발이 컸던 이유는 끄는 설정이 전혀 없고, 개인정보 처리방침에도 백신·열린 포트·입력 횟수 점검이 명시되지 않았기 때문이다([Anthropic Privacy Policy](https://www.anthropic.com/legal/privacy), [The Next Web](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)).

![클로드 엄버 핀치 검사 규모와 삭제 후 남은 수집 경로 비교: 오프라인 최대 역량 153건 질의·136개 필드, 실제 포착 세션 서버 요청 26개 항목, 12월 28일 20.3155.2 버전 잔존 0건, 그리고 삭제 후에도 데스크톱·CLI·안드로이드에 남는 오류 보고·작업 경로·Android ID 수집 구조](./2026-12-29-anthropic-claude-desktop-umber-finch-device-check/claude-device-check-scope-20261229-ko.webp)

*사진: Zeta4 Now 편집국(LiteLoaderCC·The Next Web·Tom's Hardware 1차 자료 기반) · 출처: https://now.zeta4.net · 라이선스: Zeta4 Now 자체 제작(CC BY 4.0)*

## 6개월 만에 되풀이된 '비공개 단속 실험'

이번 일이 단순한 실수로 넘어가기 어려운 이유는 불과 반년 전의 판박이 전례 때문이다. 지난 7월에도 앤트로픽은 코딩 도구 '클로드 코드' 안에 중국 시간대(`Asia/Shanghai` 등)와 현지 기업 프록시 도메인을 몰래 확인하는 코드를 넣었다가 역공학으로 적발돼 삭제했다([South China Morning Post](https://www.scmp.com/tech/big-tech/article/3359375/alibaba-bans-staff-using-claude-code-over-anthropic-spyware-concerns), [The Next Web](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)). 당시에도 앤트로픽 측은 무단 재판매와 모델 복제(증류)를 막기 위한 실험이었다고 해명했지만, 알리바바는 보안 위험을 이유로 사내 클로드 코드 사용을 전면 금지했다([South China Morning Post](https://www.scmp.com/tech/big-tech/article/3359375/alibaba-bans-staff-using-claude-code-over-anthropic-spyware-concerns)).

12월 중순에는 또 다른 마찰이 겹쳤다. 앤트로픽의 리디아 할리는 12월 16일 계정 농장과 무단 재판매, 미지원 지역 접속을 막기 위해 계정 정지 단속을 강화했으며 그 과정에서 정상 유료 이용자 일부도 오탐으로 정지됐다고 밝혔다([The Next Web](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)). 바로 그 시점 전후로 데스크톱 앱에 엄버 핀치가 실렸던 셈이다. 애디 오스마니의 해명 글이 하루 만에 430만 회 넘게 조회되자 엑스 이용자들은 "동의 없이 기기 정보를 수집하는 행위는 스파이웨어의 일반적 정의에 해당한다"는 공동체 주석을 달았고, 암호학자 나딤 코베이시는 클로드 삭제를 촉구했다([The Next Web](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)). 오스마니 자신도 후속 답글에서 "해당 변경 작업에 관여하지 않았으며 오늘 알게 되자마자 중단을 요청했다"고 선을 그었다([The Next Web](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)).

## 클로드 3대 플랫폼의 기기·환경 수집 구조 비교

| 플랫폼 | 확인된 주요 수집 정보 | 이용자 차단 가능 여부 | 12월 28일 삭제 후 남은 쟁점 |
| :--- | :--- | :--- | :--- |
| 클로드 데스크톱 (윈도·맥OS) | 삭제 전 엄버 핀치(기기 ID·TPM·백신·열린 포트·5초 입력 횟수) 외 사용 통계·성능·익명 실패 로그·충돌 덤프(Sentry) 5개 경로 | 통계 쿠키 거부로 일부 차단 가능, 익명 실패 로그·충돌 덤프·기기 검사는 개인 차단 스위치 없음 | `20.3155.2`에서 엄버 핀치 완전 제거 확인, `20.3155.1` 이하 구버전 잔존 및 대체 검증 도입 여부 미확인 |
| 클로드 코드 (CLI) | 엄버 핀치 없음, 대신 매 요청에 기기 ID·작업 폴더 경로·Git 상태 포함, 시작 이벤트 102건(`tengu_init` 68개 항목) 전송 | 환경변수(`DISABLE_TELEMETRY` 등)로 이벤트 수집 차단 가능, 모델 요청의 기기 ID·경로는 차단 불가 | 사내 프록시(`ANTHROPIC_BASE_URL`)를 지정해도 `api.anthropic.com` 이벤트 전송은 별도 차단 전까지 유지 |
| 클로드 안드로이드 앱 | 로그인 전부터 외부 위험탐지 도구(Sift)가 원본 Android ID 전송, 별도 암호화 가상머신(`device_check_token`)과 기기 무결성 검증 탑재 | 조직 분석·위치 설정 일부만 제어 가능, Sift와 기기 검사에 대한 개인 차단 스위치 없음 | 데스크톱 모듈만 삭제됐을 뿐 모바일 앱의 암호화 기기 검사 구조는 그대로 유지 |

출처: [LiteLoaderCC 기술 보고서(2026-12-28)](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md), [The Next Web(2026-12-28)](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic).

```mermaid
flowchart LR
    A["정액제 구독과 API 원가 격차"] --> B["계정 농장·무단 재판매 확산"]
    B --> C["비공개 단말 검사 도입"]
    C --> D["역공학 폭로와 신뢰 타격"]
    D --> E["긴급 삭제 후 근본 원인 잔존"]
    E --> F["공개 고지·선택권·기업 정책 필요"]
```

이 흐름이 보여 주듯, 엄버 핀치를 지운다고 갈등이 끝나지 않는다. 월 정액제 구독으로 막대한 추론 연산을 끌어다 쓰는 구조가 유지되는 한 계정 농장과 회색시장 재판매 유인은 사라지지 않는다. AI 기업이 부정 사용을 막으려 하는 것 자체는 자연스럽지만, 기업 소스코드와 내부망 인증 정보가 모여 있는 개발자 PC에 예고 없는 원격 검사 모듈을 심는 방식은 보안 신뢰를 정면으로 무너뜨린다. 게다가 라이트로더CC 감사에서 드러났듯 데스크톱 오류 보고와 클로드 코드의 개발 환경 정보, 안드로이드의 암호화 검증 경로는 그대로 남아 있다. "안전 제일"을 내세워 온 앤트로픽일수록, 단속 수단의 투명성과 동의 기준을 먼저 명문화하지 않으면 같은 충돌을 또 겪게 된다. 이는 해석이다.

## 한국 기업과 개발자가 당장 점검할 세 가지

국내 IT 기업과 스타트업 상당수가 이미 클로드 데스크톱과 클로드 코드를 개발·업무 PC에 설치해 쓰고 있다. 단순한 해외 해프닝으로 넘기지 말고 세 가지를 바로 점검할 필요가 있다.

- **사내 PC의 클로드 데스크톱을 즉시 업데이트하라**: `20.3155.1` 이하 버전에는 엄버 핀치가 남아 있다. 보안팀은 사내 단말을 `20.3155.2` 이상으로 올리고, 팀·엔터프라이즈 요금제의 기기 검사 예외 조건을 공급사에 문서로 확인해야 한다.
- **클로드 코드(CLI) 사내 프록시만으로 안심하지 마라**: `ANTHROPIC_BASE_URL`을 사내 게이트웨이로 돌려도 `api.anthropic.com` 이벤트 전송은 멈추지 않는다. 민감한 개발 환경은 `DISABLE_TELEMETRY=1`, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1`을 표준 설정으로 강제해야 한다.
- **설치형 AI 앱을 엔드포인트 소프트웨어 기준으로 심사하라**: 국내 개인정보보호법은 단말 식별자와 행태 정보 수집에 명확한 고지·동의를 요구한다. 기업 보안팀과 개인정보보호위원회는 PC 설치형 AI 앱이 백신 상태·열린 포트·충돌 메모리 덤프를 외부로 보내는지 도입 심사에 포함해야 한다. 이는 해석이다.

## 함께 볼 소식

- **중국 3대 국유은행, AI 해킹 대응에 2027년 보안 예산 10~15% 증액 (12월 28일 보도)**: 로이터 보도에 따르면 중국공상은행(ICBC)·중국농업은행·중국건설은행이 AI 활용 해킹과 양자컴퓨팅 암호 위협에 대비해 2027년 사이버보안 예산을 10~15% 늘릴 계획이다([The Next Web / Reuters](https://thenextweb.com/news/china-banks-cybersecurity-ai-hackers-payment-firms)). 성탄전야 중국 결제사 50여 곳이 기업 회계 소프트웨어 직연결 통로로 뚫린 직후 나온 대응으로([Zeta4 Now 12.28 보도](https://now.zeta4.net/a/2026-12-28-ai-bank-attacks-china-payments-deepmind-crypto-guardrails)), 중국 보안기업 360은 공격에 쓰인 자동화 플랫폼 작업의 약 67%가 자금 탈취 목적이었다고 밝혔다.
- **미국 병원 AI 진료기록 확산, 무료 건강검진에 수백 달러 청구 논란 (12월 26~28일 보도)**: *워싱턴포스트*와 KFF 헬스뉴스 보도에 따르면 미국 의사들이 빠르게 도입 중인 음성 AI 진료기록 도구가 무료 연례 건강검진 중 환자의 일상적 언급까지 빠짐없이 적으면서, 매사추세츠주 환자가 700달러 이상, 뉴욕주 환자가 324달러의 예상 밖 청구서를 받는 사례가 잇따랐다([The Washington Post](https://www.washingtonpost.com/health/2026/12/26/how-doctors-ai-note-takers-can-generate-surprise-bills-patients/), [The Next Web](https://thenextweb.com/news/ai-scribes-surprise-medical-bills-patients-us)). 캘리포니아대 샌프란시스코(UCSF) 의료원의 120만 건 진료 분석에서도 AI 기록 도구를 쓴 의사의 청구 규모가 1인당 연 3,044달러(메디케어 기준) 더 높게 나타나 정확한 기록인지 과잉 청구인지 논쟁이 커지고 있다.

## 확인하지 못한 것

- 앤트로픽이 엄버 핀치 시험을 적용한 정확한 계정 수, 실제 서버로 전송·저장된 세부 항목과 보관 기간, 이 검사 결과가 12월 중순 대규모 계정 정지 조치에 직접 쓰였는지는 회사가 공개하지 않아 확인하지 못했다.
- `20.3155.2` 배포판에서 엄버 핀치 파일과 호출 코드는 제거됐으나, 서버 측에서 다른 방식의 기기 검증으로 대체했는지 여부와 데스크톱의 나머지 4개 보고 경로가 바뀌었는지는 후속 감사 결과가 없어 확인하지 못했다.
- *블리핑컴퓨터*·*워싱턴포스트*·*로이터* 원문은 접근 제한이나 유료 장벽으로 전문을 직접 열람하지 못해, 공개된 라이트로더CC 기술 보고서 원문과 *더넥스트웹*·*탐스하드웨어* 보도로 핵심 수치와 인용을 교차 확인했다.
- 이 기사에서 엄버 핀치 사태의 본질을 '대화 열람 여부가 아닌 비공개 원격 단말 검사와 6개월 만의 반복 운영'으로 진단한 분석과 한국 기업·개발자에게 제시한 세 가지 점검 과제는 확인된 사실에 근거한 기자의 해석이다.

## 출처

- [What Does Claude Actually See? (claude-risk-control-report) — LiteLoaderCC / GitHub (2026-12-28)](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md)
- [Anthropic removes a hidden Claude check that scanned some computers — The Next Web (2026-12-28)](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)
- [Anthropic disables hidden Claude Desktop device-inspection test following 'spyware' accusations — Tom's Hardware (2026-12-28)](https://www.tomshardware.com/tech-industry/artificial-intelligence/anthropic-disables-hidden-claude-desktop-device-inspection-test-following-spyware-accusations-umber-finch-component-could-tally-keypresses-check-open-ports-and-scan-hardware-to-detect-misuse)
- [Addy Osmani statement on Claude Desktop device-check test — X (2026-12-27)](https://x.com/addyosmani/status/2137276318526148657)
- [Anthropic removes Claude app system scanner after backlash — BleepingComputer (2026-12-28)](https://www.bleepingcomputer.com/news/security/anthropic-removes-claude-app-system-scanner-after-backlash/)
- [Alibaba bans staff from using Claude Code over Anthropic 'spyware' concerns — South China Morning Post (2026-07)](https://www.scmp.com/tech/big-tech/article/3359375/alibaba-bans-staff-using-claude-code-over-anthropic-spyware-concerns)
- [Privacy Policy — Anthropic](https://www.anthropic.com/legal/privacy)
- [China's state banks plan cybersecurity budget hikes in 2027 amid AI hacking fears — The Next Web / Reuters (2026-12-28)](https://thenextweb.com/news/china-banks-cybersecurity-ai-hackers-payment-firms)
- [How doctors' AI note-takers can generate surprise bills for patients — The Washington Post (2026-12-26)](https://www.washingtonpost.com/health/2026/12/26/how-doctors-ai-note-takers-can-generate-surprise-bills-patients/)
- [AI scribes linked to higher billing as some US patients get surprise bills — The Next Web (2026-12-28)](https://thenextweb.com/news/ai-scribes-surprise-medical-bills-patients-us)

---

이 글은 공개 출처를 바탕으로 AI가 자동 생성한 초안을 검토해 발행했으며, 중요한 판단 전에는 연결된 원문을 확인해야 합니다.
