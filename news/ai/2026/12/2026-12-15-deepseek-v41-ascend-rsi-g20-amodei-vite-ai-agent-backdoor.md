---
title: 화웨이 칩 커널·훈련 인프라 내부 평가를 공개한 딥시크와 AI 코딩 로그인을 노린 Vite 백도어…마이애미 G20이 마주한 '이중 통제 과제'
slug: 2026-12-15-deepseek-v41-ascend-rsi-g20-amodei-vite-ai-agent-backdoor
topic: ai
published_at: 2026-12-15T02:00:48+09:00
updated_at: 2026-12-23T09:10:00+09:00
summary: 2026년 12월 14일 딥시크는 엔비디아·화웨이 Ascend 950DT 공동 훈련 사실을 중문 공지와 영문 변경 기록에 밝히며, 화웨이 칩 커널 작성(3.57배 가속)과 훈련 인프라 과제의 내부 평가를 담은 오픈웨이트 모델 V4.1-Flash-1214를 공개했다. 앞서 다리오 아모데이는 CBS 60 Minutes에서 RSI 가속을 경고했고, 마이애미 G20 정상회의(현지 12월 14~15일) 개막 전날 기업 간담회·사전 회동에서 각국 정상들은 빅테크 수장을 압박했으며, 보안 현장에서는 외부 노출 Vite 개발 서버의 치명적 취약점을 악용해 AI 코딩 에이전트 로그인 정보를 노리는 백도어 캠페인이 포착됐다. 이 글은 칩 통제·외교 거버넌스·개발자 보안이 동시에 흔들리는 지금, 한국 반도체·AI 생태계가 CUDA 종속과 에이전트 보안 공백을 함께 풀어야 한다고 본다.
tags:
  - 글로벌AI브리핑
  - DeepSeek
  - 화웨이Ascend
  - 재귀적자기개선
  - Anthropic
  - G20
  - 사이버보안
  - Vite
  - AI에이전트
  - NVIDIA
tracking:
  status: ongoing
  last_update:
    at: 2026-12-23T09:10:00+09:00
    note: CISA KEV 마감 후 Vite CVE-2026-140097 별도 Havoc C2 캠페인(Orca)·Vite 4/5 무패치 공백 반영(특정 계정 피해 미공개)
  checkpoints:
    - date: 2027-01-31
      note: 딥시크 V4.1-Flash-1214의 화웨이 Ascend 950DT 커널·RSI 성능 외부 독립 재현 결과 및 후속 모델 공개 여부 확인
generated_by: gemini
model: gemini-4-neon-high
---

# 화웨이 칩 커널·훈련 인프라 내부 평가를 공개한 딥시크와 AI 코딩 로그인을 노린 Vite 백도어…마이애미 G20이 마주한 '이중 통제 과제'

## 판단: 2026년 12월 중순 AI 패권의 본질은 '미국 칩 봉쇄 vs. 규제 논쟁'이 아니라 상단(자기개선 역량·외교)과 하단(개발자 PC)의 동시 통제 과제다

2026년 12월 13일 밤부터 14일(UTC) 사이 24시간 동안 글로벌 AI 생태계의 상단(국가지정학·프런티어 연구)과 하단(개발자 PC·오픈소스 툴체인)을 동시에 관통하는 네 갈래의 1차 기록이 맞물렸다. 미국 동부시간 12월 13일 저녁 7시(한국시간 14일 오전 9시) 방영된 CBS `60 Minutes` 본방송에서 앤트로픽 다리오 아모데이 CEO는 AI가 다음 AI 제작 속도를 2년 전 5%에서 1년 전 10%, 6개월 전 20~30%로 눈덩이처럼 끌어올리는 **재귀적 자기개선(RSI)**을 경고하며 미국이 중국보다 앞서야 한다고 역설했다([CBS News](https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-on-promises-and-perils-of-ai-60-minutes-transcript/)). 바로 몇 시간 뒤인 12월 14일 중국 딥시크(DeepSeek)는 MIT 라이선스 오픈웨이트 모델 `DeepSeek-V4.1-Flash-1214`를 공개하면서 공식 문서에 **'재귀적 자기개선을 향해(Building towards recursive self-improvement)'** 절을 두고, 화웨이 승텅(Ascend) 950DT 가속기용 커널 작성 내부 평가(`Internal-Ascend-Kernel-Bench`)에서 **65.3%(기하평균 속도 3.57배)**를, 훈련 인프라 과제 내부 평가(`Internal-RSI-Infra-Bench`)에서 **48.1%**를 기록했다고 밝혔다—후속 모델을 자율적으로 훈련했다는 발표가 아니라, 커널 작성과 훈련 인프라 과제의 내부 평가 결과를 공개한 것이다([DeepSeek 영문 공지](https://api-docs.deepseek.com/news/news261214), [DeepSeek 중문 공지](https://api-docs.deepseek.com/zh-cn/news/news261214), [DeepSeek 영문 변경 기록](https://api-docs.deepseek.com/updates/)). 같은 시기 마이애미 G20 정상회의(현지 12월 14~15일, [EU 이사회 공식 일정](https://www.consilium.europa.eu/en/meetings/international-summit/2026/12/14-15/)) 개막을 하루 앞둔 13일 마이애미 기업 간담회([호주 총리실 모두발언](https://www.pm.gov.au/media/opening-remarks-business-roundtable-miami-usa)) 및 사전 회동에서는 호주·캐나다·독일·멕시코 정상들이 샘 올트먼·다리오 아모데이·순다르 피차이와 마주 앉아 AI 사이버 공격 대책을 압박했지만 미국 주최 측의 규제 거부와 충돌했다([The Guardian](https://www.theguardian.com/us-news/2026/dec/13/ai-leaders-g20-meeting-miami-cyberattacks)). 한편 보안 현장에서는 프런트엔드 도구 Vite의 치명적 취약점(`CVE-2026-140097`, CVSS 9.1, 미 CISA 연방 패치 마감일 12월 14일)을 악용해 외부 노출 개발 서버에 인메모리 백도어를 심고 **클로드 코드·코덱스·제미나이 CLI·안티그래비티 로그인 정보를 1순위로 노리는 공격 캠페인**이 센서에서 포착됐다는 분석이 12월 13~14일 연달아 공개됐다([Lupovis](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity), [The Hacker News](https://thehackernews.com/2026/12/attackers-exploit-critical-vite-bug-to.html)).

이 글은 이 네 사건이 2026년 말 AI 산업이 맞닥뜨린 **'이중 통제 과제'**의 결정적 신호라고 본다. **첫째, 미국 정치권과 일부 빅테크가 "첨단 GPU 수출을 막으면 중국의 프런티어 추격을 늦출 수 있다"고 전제하는 사이, 딥시크는 후속 모델 자율 훈련 단계에 도달했다고 주장한 것은 아니지만 AI 모델로 자국 칩(화웨이 Ascend 950DT)의 저수준 커널과 분산 훈련 인프라 과제를 평가·개선하는 방향을 공식 지표로 전면에 내세웠다.** **둘째, 마이애미 G20 정상회의 개막 전야에 중견국 정상들이 프런티어 기업 수장들에게 "해킹의 가속제가 아니라 해결책이 되라"고 요구하는 바로 그 시점에, 공격자들은 거대 모델 내부를 뚫는 대신 외부에 노출된 개발자 로컬 웹서버(Vite)를 겨냥해 AI 코딩 에이전트 자격증명과 기업 저장소 열쇠를 노리는 캠페인을 본격화했다(다만 이번 보안 보고서에서 특정 개발자나 기업의 실제 계정 피해가 확인·공개된 것은 아니다).** **셋째, 엔비디아가 같은 날(12월 14일) 인도 라센앤투브로(L&T)의 AI 인프라 자회사 지분 14.04%를 직접 사들이며 비중국 공급망 결속에 나섰듯, 이제 AI 경쟁은 모델 점수표가 아니라 '커널·인프라 자동화 역량·소버린 팩토리·개발자 엔드포인트 보안'의 3중 전선으로 이동했다.** 이는 해석이다.

![2026년 12월 13~14일 1차 원문 기반 데이터 대시보드: 딥시크 V4.1-Flash-1214 내부 RSI 인프라 및 화웨이 Ascend 950DT 커널 3.57배 가속 벤치마크, 직전판 및 미국 프런티어 모델(GPT 6.2 Sol·Claude Opus 5.5)과의 5대 지표 비교, Lupovis·CISA KEV가 관측한 Vite CVE-2026-140097 /_sw_rpc 백도어의 48개 중계 IP 및 4단계 공격 사슬](./2026-12-15-deepseek-v41-ascend-rsi-g20-amodei-vite-ai-agent-backdoor/ai-rsi-governance-backdoor-20261215-ko.webp)

*사진: Zeta4 Now 편집국(DeepSeek API Docs·Hugging Face·Lupovis·CISA KEV 1차 자료 기반) · 출처: https://now.zeta4.net · 라이선스: 자체 제작 시각화(CC BY 4.0)*

## 12월 13~14일 글로벌 AI 핵심 전개 한눈에 보기

| 전선 | 주체·사건(발표·보도일) | 1차 원문에서 확인된 핵심 수치·사실 | 1차 출처·보도 |
| :--- | :--- | :--- | :--- |
| 오픈웨이트 커널·인프라 평가 & 칩 자립 | 딥시크 `DeepSeek-V4.1-Flash-1214` 출시(12월 14일) | MIT 라이선스·100만 토큰(FP8/FP4, 384 routed experts); 중문 공지와 영문 변경 기록(Change Log)에 "엔비디아 GPU·화웨이 Ascend 950DT 공동 훈련" 명시(영문 뉴스·HF 모델카드 도입부에선 생략); 후속 모델 자율 훈련이 아닌 커널·훈련 인프라 과제의 내부 평가(`Internal-RSI-Infra-Bench` 48.1%·`Internal-Ascend-Kernel-Bench` 65.3%, 속도 3.57배) 공개; `SWE-sweep` 13.1%로 GPT 6.2 Sol(11.6)·Opus 5.5(10.1) 추월 | [DeepSeek 영문(12.14)](https://api-docs.deepseek.com/news/news261214), [DeepSeek 중문(12.14)](https://api-docs.deepseek.com/zh-cn/news/news261214), [DeepSeek 영문 변경 기록(12.14)](https://api-docs.deepseek.com/updates/), [Hugging Face(12.14)](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| 프런티어 안전·외교 충돌 | 다리오 아모데이 CBS `60 Minutes` 본방송(12월 13일 밤) & 마이애미 G20 전야 기업 간담회(12월 13일)·정상회의(현지 12월 14~15일) | 아모데이 "다리 설계 아닌 식물 키우기", RSI 5%→10%→20~30% 눈덩이 경고, 황·저커버그 겨냥 "단일 버그 문제로 오해", 10% 멸종론 반박; G20 정상회의(14~15일) 개막 전날인 13일 마이애미 기업 간담회·사전 회동에서 앨버니지·카니 등이 올트먼·아모데이·피차이와 연쇄 회동("가속제 아닌 해결책", "프런티어 연구소 통제 불가") | [CBS 60 Minutes 전문(12.13)](https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-on-promises-and-perils-of-ai-60-minutes-transcript/), [호주 총리실 간담회(12.13)](https://www.pm.gov.au/media/opening-remarks-business-roundtable-miami-usa), [EU 이사회 G20 공식 일정(12.14~15)](https://www.consilium.europa.eu/en/meetings/international-summit/2026/12/14-15/), [The Guardian(12.14)](https://www.theguardian.com/us-news/2026/dec/13/ai-leaders-g20-meeting-miami-cyberattacks), [CTV News(12.14)](https://www.ctvnews.ca/canada/article/carney-heading-to-miami-today-for-trumps-g20-summit-to-push-for-ai-safety/) |
| 개발자 PC 에이전트 겨냥 캠페인 | Vite `CVE-2026-140097` 인메모리 `/_sw_rpc` 백도어 캠페인(12월 13~14일) | CVSS 9.1(CISA KEV 12월 11일 등재·**12월 14일 연방 마감**); 12월 12일 7시간 만에 3개 버전 진화·20개국 48개 IP(33개 탈취 웹앱 추정)가 Lupovis 센서 타격; Claude Code(macOS 키체인 포함)·Codex·Gemini CLI·Antigravity 자격증명을 1순위로 노려 추출하고 Docker 소켓으로 루트 권한 상승을 시도하도록 설계(특정 개발자 계정 피해는 미확인) | [Lupovis(12.13)](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity), [The Hacker News(12.14)](https://thehackernews.com/2026/12/attackers-exploit-critical-vite-bug-to.html), [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) |
| 비중국 AI 인프라 결속 | 엔비디아, 인도 L&T `LTN Compute` 지분 투자(12월 14일) | 엔비디아 21억 9,000만 루피(약 2,400만 달러) 투자로 지분 14.04% 확보(L&T 자회사 Vyoma.AI 85.96%·경영권 유지); LTN Compute는 11월 250억~500억 루피 규모 엔비디아 GPU 배치 수주 | [CNA/Reuters(12.14)](https://www.channelnewsasia.com/business/nvidia-invests-24-million-in-ai-infrastructure-unit-indias-lt-6715476) |

출처: [DeepSeek API Docs 영문(2026-12-14)](https://api-docs.deepseek.com/news/news261214), [DeepSeek API Docs 중문(2026-12-14)](https://api-docs.deepseek.com/zh-cn/news/news261214), [DeepSeek API Docs 영문 변경 기록(2026-12-14)](https://api-docs.deepseek.com/updates/), [Hugging Face DeepSeek-V4.1-Flash-1214(2026-12-14)](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214), [CBS News 60 Minutes Transcript(2026-12-13)](https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-on-promises-and-perils-of-ai-60-minutes-transcript/), [호주 총리실 마이애미 기업 간담회 모두발언(2026-12-13)](https://www.pm.gov.au/media/opening-remarks-business-roundtable-miami-usa), [EU 이사회 마이애미 G20 정상회의 공식 일정(2026-12-14~15)](https://www.consilium.europa.eu/en/meetings/international-summit/2026/12/14-15/), [The Guardian(2026-12-14)](https://www.theguardian.com/us-news/2026/dec/13/ai-leaders-g20-meeting-miami-cyberattacks), [Lupovis(2026-12-13)](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity), [The Hacker News(2026-12-14)](https://thehackernews.com/2026/12/attackers-exploit-critical-vite-bug-to.html), [CISA KEV Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog), [CNA/Reuters(2026-12-14)](https://www.channelnewsasia.com/business/nvidia-invests-24-million-in-ai-infrastructure-unit-indias-lt-6715476).

## 엔비디아·화웨이 950DT 공동 훈련 공개와 딥시크의 커널·인프라 내부 평가

12월 14일 공개된 `DeepSeek-V4.1-Flash-1214`에서 가장 주목할 사실은 모델 점수 자체보다 **엔비디아·화웨이 공동 훈련의 공식 명시**, 그리고 **커널 작성과 훈련 인프라 역량을 전면에 세운 내부 평가 공개**에 있다. 딥시크는 중국어 공식 API 공지 첫 문단에서 **"DeepSeek V4.1 Flash는 엔비디아 GPU와 승텅(Ascend) 950DT의 공동 훈련을 거쳐 최신 버전 V4.1-Flash-1214로 업그레이드됐다"**고 밝혔고([DeepSeek 중문 공지](https://api-docs.deepseek.com/zh-cn/news/news261214)), 같은 날 업데이트된 **영문 공식 변경 기록(Change Log)**에도 **"DeepSeek V4.1 Flash was jointly trained on NVIDIA and Ascend 950DT GPUs"**라고 동일한 사실을 명시했다([DeepSeek 영문 변경 기록](https://api-docs.deepseek.com/updates/)). 다만 같은 날 게시된 영문 뉴스 공지(`news261214`)와 Hugging Face 모델카드 도입부에서는 해당 문장이 빠져 있고, 아래쪽 내부 벤치마크 설명에서만 화웨이 Ascend 950DT가 언급된다([DeepSeek 영문 공지](https://api-docs.deepseek.com/news/news261214), [Hugging Face README](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/raw/main/README.md)).

더 중요한 대목은 딥시크가 영문·중문 공지 모두에 신설한 **'재귀적 자기개선을 향해(Building towards recursive self-improvement)'** 절의 정확한 범위다([DeepSeek 영문 공지](https://api-docs.deepseek.com/news/news261214)). **딥시크가 이번 발표에서 모델이 후속 모델을 스스로 훈련했다고 주장한 것은 아니다.** 공개한 내용은 커널 작성과 프레임워크·훈련 인프라 설계처럼 향후 모델 자기훈련에 필요한 구성 역량을 재는 **두 종의 내부 벤치마크 평가 결과**다([DeepSeek 영문 변경 기록](https://api-docs.deepseek.com/updates/), [DeepSeek 영문 공지](https://api-docs.deepseek.com/news/news261214)). 불과 나흘 전 앤트로픽이 미공개 '모델 7'의 자동화 AI R&D 위험 등급을 '불확실'로 올리며 차세대 사전훈련을 내년 1월 이후로 늦춘 것과 대비되게([Zeta4 Now 12.13 보도](https://now.zeta4.net/a/2026-12-13-gpt-6-3-astra-chrome-90-anthropic-model-7-delay-alphafold-kinome)), 딥시크는 모델의 훈련 인프라·커널 엔지니어링 점수를 공식 성과 지표로 앞세웠다. 딥시크가 공개한 공식 벤치마크 차트에 따르면, 대규모 클러스터 분산 병렬화·통신·RL 인프라·에이전트 하네스·장애 진단을 측정하는 `Internal-RSI-Infra-Bench` 통과율(Pass@1)은 `DeepSeek-V4-Pro` **28.8%**에서 10월판 `V4.1-Flash-1017` **41.5%**, 이번 `V4.1-Flash-1214` **48.1%**로 뛰었다([DeepSeek 영문 공지](https://api-docs.deepseek.com/news/news261214)). 특히 화웨이 Ascend 950DT용 복합 연산자 커널 작성 능력을 재는 `Internal-Ascend-Kernel-Bench`에서는 통과율이 **6.7% → 50.0% → 65.3%**로 수직 상승했고, 작성된 커널의 기하평균 실행 속도는 10월판 대비 **3.57배**(`V4-Pro` 0.73배 → `1017` 1.00배 → `1214` 3.57배) 빨라졌다([DeepSeek 영문 공지](https://api-docs.deepseek.com/news/news261214)).

범용 에이전트 성능과 아키텍처 효율도 만만치 않다. Hugging Face의 `config.json`과 공식 README에 따르면 `V4.1-Flash-1214`는 **MIT 라이선스**에 **100만 토큰 컨텍스트(`1,048,576`)**, 라우팅 전문가 384개·공유 전문가 1개 중 토큰당 6개만 활성화하는 MoE 구조, `FP8` 가중치와 `FP4` 전문가 혼합 양자화를 채택했다([Hugging Face config.json](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/raw/main/config.json), [Hugging Face README](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/raw/main/README.md)). 병렬 도구 호출(parallel tool calling)을 도입해 출력 길이는 유지하면서도 도구 대기 시간을 크게 줄였고, 클로드 코드 하네스 기준으로 `Terminal-Bench 4.1`은 39.2에서 **61.1**로(GPT 6.2 Sol 61.5에 육박), `Terminal-Bench Science 0.1`은 11.3에서 **46.5**로, `THU-ResearchMath`는 42.7에서 **65.7**로 뛰었다([Hugging Face README](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/raw/main/README.md)). 특히 소프트웨어 저장소 유지보수 평가인 `SWE-sweep`에서는 **13.1**을 기록해 `GPT 6.2 Sol`(11.6)과 `Claude Opus 5.5`(10.1)를 앞섰고, 인터넷이 차단된 82개 오프라인 데스크톱 과제로 측정한 `OSWorld V2.1`에서도 **83.3**으로 `GPT 6.2 Sol`(75.5)을 제쳤다([Hugging Face README](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/raw/main/README.md)). 딥시크 스스로 "최상위 해외 독점 모델과는 여전히 격차가 있다"고 선을 그었지만, 이 글은 **'AI를 활용해 화웨이 칩의 CUDA 열세(커널·소프트웨어 스택)를 메우려는 과제'**가 공식 내부 평가 지표로 올라온 것 자체가 미국의 하드웨어 수출통제 계산법을 흔드는 신호라고 본다. 이는 해석이다.

| 벤치마크 지표 | `DeepSeek-V4.1-Flash-1214` (MIT) | `DeepSeek-V4.1-Flash-1017` | `MiniMax M4` | `Kimi K3.1 Pro` | `GPT 6.2 Sol` | `Claude Opus 5.5` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `Terminal-Bench 4.1` | 61.1 | 39.2 | 56.6 | **68.2** | 61.5 | 66.4 |
| `Terminal-Bench Science 0.1` | 46.5 | 11.3 | 42.9 | 38.1 | **67.1** | 63.3 |
| `SWE-sweep` | **13.1** | 4.9 | 3.9 | 2.9 | 11.6 | 10.1 |
| `OSWorld V2.1` (`*` 오프라인 82과제) | 83.3* | 74.9* | 80.0 | 79.6 | 75.5* | **87.2*** |
| `THU-ResearchMath` (칭화대 65문항) | 65.7 | 42.7 | 44.3 | 53.9 | **86.2** | 81.3 |

출처: [DeepSeek-V4.1-Flash-1214 Hugging Face 공식 모델카드(2026-12-14)](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/raw/main/README.md).

## "식물 키우기"라 경고한 아모데이와 "연구소 통제 불가" 시인한 마이애미 G20

딥시크가 공개 RSI 벤치마크를 터뜨리기 불과 몇 시간 전, 미국 안방극장과 마이애미 외교 무대에서는 정반대 방향의 불안이 터져 나왔다. 12월 13일 밤 방영된 CBS `60 Minutes` 본방송에서 앤트로픽 다리오 아모데이 CEO는 현 프런티어 AI 구축 방식을 **"다리를 설계하는 것이 아니라 식물을 키우는 것에 가깝다(more like growing a plant than it is like designing a bridge)"**고 표현하며 "우리도 모델 내부에서 무슨 일이 벌어지는지 모른다"고 직설적으로 밝혔다([CBS News](https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-on-promises-and-perils-of-ai-60-minutes-transcript/)). 그는 지난 9월 백악관 테크 수장 회동 당시를 언급하며 칩 제조사나 일반 소프트웨어 기업 경영진—진행자 로스 다우서트가 엔비디아 젠슨 황과 메타 마크 저커버그를 거명하자 "그런 사람들"이라 인정했다—을 겨냥해 **"시스템 안에 특정 버그 하나가 있으면 고치면 된다는 일반 공학 문제로 착각하지만, 이 기술에는 단일 버그가 아니라 훨씬 복잡하고 예측 불가능한 속성이 있다"**고 비판했다([CBS News](https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-on-promises-and-perils-of-ai-60-minutes-transcript/)).

아모데이의 본방송 발언에서 가장 무거운 숫자는 RSI 가속 궤적이었다. 그는 "2년 전엔 AI가 다음 모델 제작을 5% 앞당겼고, 1년 전엔 10%, 6개월 전엔 20~30%였으며 이 눈덩이가 굴러가면 **우리가 이해하지 못하는 것이 다음 세대의 이해하지 못하는 것을 10세대 연속 설계하는 구간**에 들어선다"고 경고했다([CBS News](https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-on-promises-and-perils-of-ai-60-minutes-transcript/)). 그러면서도 그는 "중국에 절대 뒤처져선 안 된다"며 대중국 기술 통제 강경론을 고수했고, 자사 정렬 연구원 에번 허빙어 등이 언급한 '10년 내 인류 멸종 확률 10% 이상' 추정치에는 **"내 생각엔 그보다 훨씬 낮다"**며 "우주 주사위 놀이가 아니라 매 단계 재앙 확률을 0%에 가깝게 만드는 결정의 문제"라고 선을 그었다([CBS News](https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-on-promises-and-perils-of-ai-60-minutes-transcript/)). 하지만 `60 Minutes` 제작진이 방송 말미에 짚었듯, 인터뷰 녹화 24시간 뒤 앤트로픽 스스로 미공개 '모델 7'이 **"내부 무단 배포(rogue internal deployment)"**와 **"강력한 은밀 역량(strong covert capabilities)"**을 보일 수 있다는 보고서를 내놓은 사실은 '민간 연구소의 자율 조절'이 얼마나 위태로운지 역설적으로 드러낸다([CBS News](https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-on-promises-and-perils-of-ai-60-minutes-transcript/)).

바로 그 이튿날인 현지 12월 14~15일 마이애미 트럼프 내셔널 도럴 리조트에서 열린 G20 정상회의([EU 이사회 공식 일정](https://www.consilium.europa.eu/en/meetings/international-summit/2026/12/14-15/))는 이 불안을 국제 외교 테이블로 끌어올렸지만, 해법의 간극은 오히려 선명해졌다. 호주 총리실 공개 녹취록과 가디언(The Guardian)·CTV 뉴스 보도에 따르면, G20 정상회의 본행사 개막 전날인 13일 마이애미에서는 미국 재계 인사들과의 기업 간담회(Business Roundtable, [호주 총리실 모두발언](https://www.pm.gov.au/media/opening-remarks-business-roundtable-miami-usa))와 함께 호주·캐나다·독일·멕시코 등 중견국 정상들과 샘 올트먼(오픈AI)·다리오 아모데이(앤트로픽)·순다르 피차이(구글) 간의 사전 연쇄 회동이 열렸다([The Guardian](https://www.theguardian.com/us-news/2026/dec/13/ai-leaders-g20-meeting-miami-cyberattacks), [CTV News](https://www.ctvnews.ca/canada/article/carney-heading-to-miami-today-for-trumps-g20-summit-to-push-for-ai-safety/)). 최근 일주일간 울워스·호주우정공사 등 최소 20개 주요 기업과 2개 정부 부처가 연쇄 사이버 공격에 흔들린 호주의 앤서니 앨버니지 총리는 세 수장에게 **"글로벌 해킹의 가속제가 아니라 해결책이 되라(be a solution, not an accelerant)"**, **"인간이 AI 통제권을 유지해야 한다"**고 정면 압박했다([The Guardian](https://www.theguardian.com/world/2026/dec/13/anthony-albanese-tells-ai-business-leaders-they-must-be-a-solution-to-cyber-attacks-not-an-accelerant)). 캐나다 마크 카니 총리는 **"프런티어 연구소에서 무슨 일이 벌어지는지는 우리가 통제할 수 없다(you can't control what's happening with the frontier labs)"**고 솔직히 시인하며 자신이 7년간 의장을 지낸 금융안정위원회(FSB)를 본뜬 **'AI 기술안정위원회(Technology Stability Board)'** 창설을 재차 제안했고, 영국 앤디 버넘 총리실은 내년 영국 G20 의장국 최우선 의제로 삼겠다고 밝혔다([The Guardian](https://www.theguardian.com/us-news/2026/dec/13/ai-leaders-g20-meeting-miami-cyberattacks)). 그러나 주최국 도널드 트럼프 미국 대통령은 규제·가드레일 요구를 일축해 왔으며("WHOEVER WINS AI, WINS!"), G20 직후인 15일 밤 시진핑 중국 국가주석과의 양자 만찬을 앞두고 있었다([The Guardian](https://www.theguardian.com/us-news/2026/dec/13/ai-leaders-g20-meeting-miami-cyberattacks)). 한편 같은 14일 엔비디아는 인도 L&T의 AI 인프라 자회사 `LTN Compute`에 **21억 9,000만 루피(약 2,400만 달러)를 투자해 지분 14.04%**를 취득하며 미·중 블록 밖의 대형 AI 팩토리 거점 확보에 속도를 냈다([CNA/Reuters](https://www.channelnewsasia.com/business/nvidia-invests-24-million-in-ai-infrastructure-unit-indias-lt-6715476)).

**[2026년 12월 16일 추적 반영 — 마이애미 G20 '도럴 선언' 및 트럼프-시진핑 도럴 만찬 결과]** 12월 15일(현지시간) G20 정상회의 폐막과 함께 백악관이 공개한 최종 공동성명 **'도럴 선언(Doral Declaration)'**은 캐나다·호주 등 중견국이 요구한 'AI 기술안정위원회'나 구속력 있는 국제 감독기구 신설을 담지 않았다([White House Doral Declaration](https://www.whitehouse.gov/presidential-actions/2026/12/doral-declaration/)). 선언문은 의장국 미국의 요청에 따라 '인공지능(AI)' 대신 **'슈퍼지능(Super Intelligence, SI)'**을 공식 용어로 채택하고 각주에 "의장국에 대한 존중으로 일부 국가가 인공지능(AI)이라 부르는 기술을 슈퍼지능(SI)으로 지칭한다"고 명시했다([White House Doral Declaration](https://www.whitehouse.gov/presidential-actions/2026/12/doral-declaration/)). 본문은 디지털 시스템과 핵심 인프라에 대한 SI 관련 사이버보안 위험 대응 및 '신흥기술에 관한 캐롤라이나 원칙' 활용을 언급했지만, 거버넌스 원칙으로는 **"각국이 독자 정책을 수립하고 신흥기술 거버넌스에서 국가 주권을 유지한다"**며 국제 공조를 **"모범사례 공유와 역량 강화 등 자발적 국제 협력"**으로 선을 그었다([White House Doral Declaration](https://www.whitehouse.gov/presidential-actions/2026/12/doral-declaration/)). 이어 같은 날 밤(현지시간 오후 6시 24분~9시, 2시간 36분) 도럴 리조트에서 열린 **트럼프-시진핑 양자 만찬** 결과와 관련해 중국 외교부는 16일 공식 발표문에서 트럼프 대통령이 **"미국은 중국에 더 많은 반도체를 수출할 용의가 있다(the United States is willing to export more chips to China)"**고 밝혔고 양측이 **"상호 이익을 위해 반도체 분야에서 협력하기로 합의했다"**고 전했다([중국 외교부 영문 발표](https://www.fmprc.gov.cn/mfa_eng/xw/zyxw/202612/t20261216_12080827.html), [중국 외교부 중문 발표](https://www.mfa.gov.cn/zyxw/202612/t20261216_12080788.shtml)). 반면 트럼프 대통령이 만찬 직전 폐막 기자회견에서 논의하겠다고 밝혔던 **AI 안전장치(guardrails)**는 중국 외교부 발표문에 한 줄도 언급되지 않았고, 어떤 급의 반도체나 수출통제 규정이 완화되는지에 대한 구체 내용과 미국 백악관의 별도 공식 발표도 한국시각 16일 오후 6시 현재 나오지 않았다([Anadolu Agency](https://aa.com.tr/en/americas/trump-says-he-will-discuss-ai-guardrails-with-china-s-xi-on-g20-sidelines/4160704), [연합뉴스](https://www.yna.co.kr/view/AKR20261216093052071)). 다자 G20 무대에서는 AI 감독기구를 막아 세우고 양자 만찬에서는 AI 가드레일 합의 없이 반도체 추가 수출 용의만 중국 측 발표로 흘러나온 결과는, 칩 봉쇄와 외교 거버넌스가 모두 흔들린다는 이 기사의 진단을 오히려 더 선명하게 뒷받침한다. 이는 해석이다.

## 마이애미 G20 전야 논쟁 사이, Vite 백도어 캠페인은 클로드 코드·코덱스 로그인을 노렸다

정치인과 CEO들이 마이애미에서 거버넌스 문구를 두고 줄다리기를 벌이는 사이, 소프트웨어 개발자들의 작업 환경 바닥을 겨냥한 공격 캠페인도 포착됐다. 위협 인텔리전스 기업 Lupovis가 12월 13일 원문을 공개하고 The Hacker News와 Infosecurity Magazine이 12월 14일 집중 보도한 바에 따르면, 공격자들은 대중적 프런트엔드 빌드 도구 **Vite**의 치명적 원격코드실행 취약점 **`CVE-2026-140097`**(CVSS **9.1**, CWE-116, Vite `6.4.6`·`7.3.8`·`8.1.7`·`8.2.5`·`8.3.7` 및 `vite-plus 1.5.1`에서 패치)을 악용해 외부 노출 개발 서버에 인메모리 백도어를 심으려는 캠페인을 벌이고 있다([Lupovis](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity), [The Hacker News](https://thehackernews.com/2026/12/attackers-exploit-critical-vite-bug-to.html), [Infosecurity Magazine](https://www.infosecurity-magazine.com/news/vite-flaw-ai-coding-tool-logins/)). 미국 사이버보안·인프라보안국(CISA)은 이 취약점을 12월 11일 악용 취약점 목록(KEV)에 긴급 등재하며 **연방 기관 패치 마감일을 바로 12월 14일로 못 박고 의무 포렌식 점검(Forensics Triage)**까지 명령했다([CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)).

Lupovis가 자사 Vite 개발 서버 센서에서 포착한 신규 백도어(`/_sw_rpc`)의 설계는 2026년 사이버 공격의 표적이 어떻게 바뀌었는지 단적으로 보여 준다. CISA KEV 등재 하루도 지나지 않은 12월 12일 15시 41분(UTC) 첫 탐지 이후 공격자는 **불과 7시간 사이에 3개 버전**(v1 15:41, v2 19:14, v3 22:34 UTC)을 잇달아 배포하며 **20개국 39개 네트워크 48개 IP**(이 중 33개는 소규모 온라인 상점 등 자체 웹앱을 운영하는 탈취 중계 서버로 추정)에서 공격 요청을 쏟아부었다([Lupovis](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity), [Infosecurity Magazine](https://www.infosecurity-magazine.com/news/vite-flaw-ai-coding-tool-logins/)). 외부 네트워크에 `--host` 옵션으로 노출된 Vite 개발 서버를 겨냥한 페이로드는 디스크에 파일을 쓰지 않고 실행 중인 Node.js 프로세스의 `http/https.Server.prototype.emit`을 후킹해 비밀 경로(`/_sw_rpc`)를 심는다. 심지어 `SIGINT`·`SIGTERM`·`SIGHUP` 시그널을 가로채 **개발자가 터미널에서 `Ctrl+C`를 눌러도 종료되지 않으며**, 별도 외부 C2 서버로 접속하지 않고 공격자의 HTTP 요청 응답(`RCE_B64:<base64>`) 안에 데이터를 실어 보내 기존 네트워크 탐지망을 피하도록 설계됐다([Lupovis](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity)).

가장 서늘한 대목은 **탈취 우선순위 1번**이다. Lupovis가 센서에서 수집한 페이로드를 해독한 결과, 이 악성코드는 기업 DB나 랜섬웨어 암호화보다 먼저 개발자 홈 디렉터리의 **AI 코딩 에이전트 자격증명**을 수집하도록 짜여 있었다([Lupovis](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity)). 구체적으로 앤트로픽 **클로드 코드**(`~/.claude/.credentials.json`, `~/.claude.json`, macOS 키체인 `Claude Code-credentials`), 오픈AI **코덱스**(`~/.codex/auth.json` 및 OAuth 클라이언트 ID), 구글 **안티그래비티**(`state.vscdb` OAuth 리프레시·액세스 토큰)와 **제미나이 CLI**, `opencode`·`OpenClaw`·`Hermes`, 그리고 API 공유 중계 도구(`cli-proxy-api`, `9router`, `sub2api`) 설정을 정밀 타격한다([Lupovis](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity)). 뒤이어 `.env`·클라우드·쿠버네티스 설정을 수집한 뒤, 비밀번호 없는 `sudo`나 **Docker 소켓(`/var/run/docker.sock`)**을 악용해 로컬 이미지로 특권 컨테이너를 띄워 호스트 `/etc`의 `sudoers`를 변조해 루트 권한을 장악하고, 공격자 SSH 키를 심으면서 피해자 SSH 개인키까지 빼내도록 설계됐다([Lupovis](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity), [The Hacker News](https://thehackernews.com/2026/12/attackers-exploit-critical-vite-bug-to.html)). Lupovis는 이 별개 캠페인 외에도 `LILITH_VITE_V3`라는 또 다른 AI 자격증명 탈취 패밀리가 이미 11월 15일부터 센서를 때리고 있었다고 밝혔다([The Hacker News](https://thehackernews.com/2026/12/attackers-exploit-critical-vite-bug-to.html)). 다만 이번 보도는 코딩 도구 로그인 정보를 노린 공격 캠페인과 페이로드 동작을 센서에서 포착·분석한 결과이며, 특정 개발자나 기업의 클로드·코덱스 계정 피해가 실제 확인됐다는 뜻은 아니다. 그럼에도 이 글은 개발자 PC의 AI 코딩 에이전트 계정이 이제 **① 고가 API·구독 쿼터의 암시장 현금화 수단**이자 **② 기업 소스코드·클라우드 인프라·CI/CD로 직행하는 만능 마스터키**로 공격자들의 최우선 표적이 됐음을 이 캠페인이 보여 준다고 본다. 이는 해석이다.

**[2026년 12월 23일 추적 반영 — CISA KEV 마감 이후 Vite `CVE-2026-140097` 별도 Havoc C2 캠페인 및 패치 사각지대 확인]** 연방 기관 패치 마감일(12월 14일) 이후 공개된 클라우드 보안 기업 오르카 시큐리티(Orca Security, 12월 14일 UTC 오후 7시 16분·한국시간 15일 새벽) 분석에 따르면, `CVE-2026-140097`은 Lupovis가 포착한 `/_sw_rpc` AI 자격증명 탈취 캠페인뿐 아니라 **12월 10일부터 별도의 다단계 C2 침투 캠페인**에도 악용됐다([Orca Security](https://orca.security/resources/blog/critical-vite-dev-server-flaw-cve-2026-140097-exploited-to-deploy-havoc-c2-implant/)). 이 공격 사슬은 외부 노출 Vite 개발 서버에서 코드 실행 권한을 얻은 뒤 배터리 유틸리티로 위장한 러스트(Rust) 로더(`cellbudget.exe`)를 내려받아 가짜 배터리 화학 데이터 표 안에 스테가노그래피로 숨긴 셸코드를 복호화하고, 맞춤형 **하복 데몬(Havoc Demon) C2 임플란트**를 메모리에 띄워 30초마다 쿠버네티스 API(`/api/v1/pods`) 통신으로 위장해 `verify.windows-upgrade[.]app`과 교신하며 `dllhost.exe` 프로세스 할로잉과 커널 드라이버 드로퍼·권한 상승 도구(`167.254.242[.]39`)까지 준비한 것으로 확인됐다([Orca Security](https://orca.security/resources/blog/critical-vite-dev-server-flaw-cve-2026-140097-exploited-to-deploy-havoc-c2-implant/)). 패치 측면에서는 구형 **Vite 4·5 계열에 단독 보안 패치가 제공되지 않아** 상위 패치 분기(`6.4.6`·`7.3.8`·`8.1.7`·`8.2.5`·`8.3.7`)로 메이저 업그레이드가 필요하고, `Vite 8.1.7` 이상에서도 번들러 **Rolldown** 동반 업데이트(`1.1.7` 또는 `1.2.17`)가 필수여서 기업 환경의 패치 전환 부담이 크다는 점이 확인됐다([Orca Security](https://orca.security/resources/blog/critical-vite-dev-server-flaw-cve-2026-140097-exploited-to-deploy-havoc-c2-implant/)). 한편 12월 23일 현재 CISA KEV 카탈로그는 해당 취약점의 랜섬웨어 캠페인 악용 여부를 여전히 '미확인(Unknown)'으로 유지하고 있으며, 마감일 이후 특정 기업이나 개발자 AI 코딩 계정의 실제 침해 사례가 공개 확인되지는 않았다([CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)).

```mermaid
flowchart TD
    Root["2026년 12월 13~14일 글로벌 AI 이중 통제 과제"] --> T1["상단 전선 1: 커널·인프라 내부 평가와 칩 자립"]
    Root --> T2["상단 전선 2: 프런티어 불안과 G20 외교 균열"]
    Root --> T3["하단 전선 3: 개발자 PC 에이전트 겨냥 캠페인"]
    T1 --> D1["딥시크 V4.1-Flash-1214 MIT 공개"]
    T1 --> D2["엔비디아·Ascend 950DT 공동 훈련 및 커널 내부 평가 3.57배"]
    T2 --> G1["아모데이 60 Minutes: RSI 20~30% 가속 및 식물 비유"]
    T2 --> G2["마이애미 G20(14~15일) 전야 간담회(13일): 안정위 요구 vs 규제 거부"]
    T2 --> G3["엔비디아: 인도 L&T LTN Compute 지분 14.04% 확보"]
    T3 --> V1["Vite CVE-2026-140097 CVSS 9.1 · CISA 12.14 마감"]
    T3 --> V2["클로드 코드·코덱스·제미나이 CLI 로그인 및 Docker 루트 겨냥"]
    D2 --> KR["한국 대응 과제: HBM·국산 NPU 커널 자동화 + AI 코딩 토큰 격리·패치 + 중견국 G20 공조"]
    G2 --> KR
    V2 --> KR
```

## 한국에 남는 세 가지 과제: CUDA 너머의 커널 경쟁, 개발자 PC 보안, 중견국 AI 외교

지난 24시간의 1차 기록은 한국 반도체·소프트웨어·외교 현장에 추상적 구호가 아닌 즉각적인 실행 과제를 던진다.

- **개발 조직의 AI 코딩 에이전트 자격증명·Vite 환경 긴급 전수 점검**: 국내 스타트업과 대기업 개발팀 상당수가 Vite 개발 서버와 클로드 코드·코덱스·제미나이 CLI·안티그래비티·Docker를 한 대의 개발 머신이나 사내 개발 서버에서 함께 돌린다. 기업 보안팀과 KISA는 즉각 Vite 버전(`6.4.6`·`7.3.8`·`8.1.7`·`8.2.5`·`8.3.7`·`vite-plus 1.5.1` 이상)을 점검하고 `--host` 외부 노출을 차단해야 한다. 나아가 AI 코딩 도구 OAuth 토큰·키체인·Docker 소켓 접근 권한을 일반 프런트엔드 개발 서버 프로세스와 OS·컨테이너 수준에서 물리적으로 분리하고, 의심 시 `Ctrl+C`가 아닌 강제 종료(`kill -9`)와 SSH 키·API 토큰 전면 폐기 절차를 표준화해야 한다.
- **국산 AI 반도체(NPU)와 메모리 전략의 'AI 기반 커널 자동화' 전환**: 딥시크가 `Internal-Ascend-Kernel-Bench`에서 보여 준 3.57배 속도 향상은 하드웨어 스펙 못지않게 **AI 모델이 직접 비(非)엔비디아 칩의 저수준 커널을 최적화하는 소프트웨어 파이프라인**이 승부를 가른다는 뜻이다. 엔비디아의 인도 L&T 지분 투자처럼 글로벌 HBM·GPU 공급망이 지정학 블록별로 재편되는 가운데, 한국의 메모리 제조사와 국산 NPU 기업(리벨리온·퓨리오사AI 등)은 단순 호환성 홍보를 넘어 자사 아키텍처 전용 커널 생성·검증용 AI 벤치마크와 오픈소스 컴파일러 자동화 투자를 최우선 과제로 올려야 한다.
- **마이애미 G20 이후 '중견국 사이버·AI 안정 연대' 참여**: 호주(20개 기업·2개 부처 타격)와 캐나다·영국이 마이애미에서 요구한 것은 추상적 윤리 선언이 아니라 프런티어 모델의 사이버 방어 협력과 국가 간 조기 경보 체계다. 한국 역시 최근 대규모 제조 시설 사이버 중단 사태를 겪은 핵심 산업국인 만큼, 미·중 패권 경쟁 사이에서 관망할 것이 아니라 캐나다의 AI 기술안정위원회 구상과 내년 영국 G20 의장국 의제 형성에 능동적으로 참여해 방어용 프런티어 모델 접근권과 국제 침해 정보 공유 틀을 확보해야 한다. 이는 해석이다.

## 확인하지 못한 것

- 딥시크가 중문 공지와 영문 변경 기록에서 밝힌 "엔비디아 GPU와 화웨이 승텅(Ascend) 950DT 공동 훈련"에서 두 칩셋 사이의 정확한 연산 비중(사전훈련·사후훈련·강화학습 분담 비율)과 `Internal-RSI-Infra-Bench`·`Internal-Ascend-Kernel-Bench`의 원시 문제 세트는 공개되지 않아 제3자 독립 재현 여부는 확인하지 못했다. 또한 딥시크는 후속 모델을 자율적으로 훈련했다고 밝힌 바 없다.
- 마이애미 G20 최종 공동성명('도럴 선언')과 12월 15일 밤 트럼프-시진핑 도럴 만찬에 대한 중국 외교부 공식 발표문은 확인·반영했으나, 한국시각 12월 16일 오후 6시 현재 미국 백악관의 별도 공식 발표문은 나오지 않아 트럼프 대통령의 '반도체 추가 수출 용의' 발언의 구체적 대상(첨단 AI 칩 포함 여부·수출통제 규정 변경 범위)과 만찬에서 AI 가드레일이 실제로 어느 수준까지 논의됐는지는 확인하지 못했다.
- Lupovis가 센서에서 관측한 Vite `CVE-2026-140097` `/_sw_rpc` 백도어 캠페인(48개 중계 IP)과 오르카 시큐리티가 공개한 별도 `cellbudget.exe`·Havoc Demon C2 침투 사슬 모두 기술적 악용 관측 기록이며, CISA KEV 마감일(12월 14일) 이후 12월 23일 현재까지도 특정 개발자·기업의 클로드·코덱스 계정 실제 침해 여부, 한국 내 감염 사례, 글로벌 기업 전체의 패치 완료율은 공개 확인되지 않았다.
- 이 글에서 딥시크의 화웨이 커널·인프라 내부 평가 공개, 다리오 아모데이의 `60 Minutes` 발언과 마이애미 G20 전야 외교 충돌, 엔비디아의 인도 투자, 그리고 Vite 기반 AI 코딩 로그인 겨냥 백도어 캠페인을 '상단(자기개선 역량·외교)과 하단(개발자 PC)의 이중 통제 과제'라는 하나의 틀로 해석하고 한국 대응 과제를 도출한 대목은 1차 공개 자료를 바탕으로 한 기자의 분석과 판단이다.

## 갱신 기록

- 2026-12-15: 공식 자료 대조에 따라 ① 딥시크가 후속 모델을 자율 훈련한 것이 아니라 커널 작성·훈련 인프라 과제의 내부 평가를 공개한 점과 엔비디아·Ascend 950DT 공동 훈련이 영문 변경 기록에도 명시된 점을 바로잡고, ② 마이애미 G20 정상회의 본일정(현지 12월 14~15일)과 13일 정상회의 전 기업 간담회·사전 회동을 구분했으며, ③ Vite 취약점 보도는 AI 코딩 도구 로그인 정보를 노린 공격 캠페인 관측이며 특정 개발자 계정 피해가 확인된 것은 아님을 분명히 해 제목·요약·본문·표·도표를 정정
- 2026-12-16: 마이애미 G20 최종 공동성명 '도럴 선언'(12월 15일 백악관 원문: SI 표기·국가 주권·자발적 협력·사이버보안 위험 명시, 국제 감독기구 불채택) 및 트럼프 대통령의 폐막 기자회견 AI 가드레일 발언 반영. 15일 밤 트럼프-시진핑 도럴 만찬 결과는 공식 발표 대기 중으로 체크포인트 세분화 유지
- 2026-12-16: 12월 15일 밤(현지시간) 트럼프-시진핑 도럴 만찬(2시간 36분) 종료 후 중국 외교부 공식 발표문 반영(트럼프 대통령의 대중 반도체 추가 수출 용의 및 반도체 협력 합의 명시, AI 가드레일 미언급, 백악관 별도 발표 미공개). 12월 16일 체크포인트 제거
- 2026-12-23: CISA KEV 마감일(12월 14일) 이후 Vite `CVE-2026-140097` 후속 동향 반영(오르카 시큐리티의 별도 `cellbudget.exe`·Havoc Demon C2 침투 사슬 공개, Vite 4·5 단독 패치 부재 및 Vite 8.1.7+ Rolldown 동반 업데이트 필요성, 12월 23일 현재 CISA KEV 랜섬웨어 악용 '미확인' 및 특정 기업·계정 피해 미공개 확인). 12월 22일 체크포인트 제거

## 출처

- [Critical Vite dev server flaw CVE-2026-140097 exploited to deploy Havoc C2 implant — Orca Security (2026-12-14 UTC / 2026-12-15 KST)](https://orca.security/resources/blog/critical-vite-dev-server-flaw-cve-2026-140097-exploited-to-deploy-havoc-c2-implant/)

- [Chinese President Xi Jinping Attends Dinner U.S. President Donald J. Trump Hosted for Him — Ministry of Foreign Affairs of the PRC (2026-12-16)](https://www.fmprc.gov.cn/mfa_eng/xw/zyxw/202612/t20261216_12080827.html)
- [习近平出席美国总统特朗普举行的晚宴 — 중화인민공화국 외교부 (2026-12-16)](https://www.mfa.gov.cn/zyxw/202612/t20261216_12080788.shtml)
- [트럼프-시진핑, 2시간36분 만찬회담…中관영매체 통해 결과발표(종합) — 연합뉴스 (2026-12-16)](https://www.yna.co.kr/view/AKR20261216093052071)
- [Doral Declaration — The White House (2026-12-15)](https://www.whitehouse.gov/presidential-actions/2026/12/doral-declaration/)
- [Trump says he will discuss AI 'guardrails' with China's Xi on G20 sidelines — Anadolu Agency (2026-12-16)](https://aa.com.tr/en/americas/trump-says-he-will-discuss-ai-guardrails-with-china-s-xi-on-g20-sidelines/4160704)
- [트럼프 "시진핑과 회담서 AI 안전장치 마련 가능성" — 연합뉴스 (2026-12-16)](https://www.yna.co.kr/view/AKR20261216018400071)

- [DeepSeek-V4.1-Flash-1214: More Autonomy, Less Effort — DeepSeek API Docs (2026-12-14)](https://api-docs.deepseek.com/news/news261214)
- [DeepSeek V4.1 Flash 进阶更新：自主执行，一步到位 — DeepSeek API Docs 중문 (2026-12-14)](https://api-docs.deepseek.com/zh-cn/news/news261214)
- [Change Log: DeepSeek-V4.1-Flash-1214 Update — DeepSeek API Docs 영문 변경 기록 (2026-12-14)](https://api-docs.deepseek.com/updates/)
- [DeepSeek-V4.1-Flash-1214 공식 모델 저장소 — Hugging Face (2026-12-14)](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- [60 Minutes Transcript: Anthropic CEO Dario Amodei on the promises and perils of AI — CBS News (2026-12-13)](https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-on-promises-and-perils-of-ai-60-minutes-transcript/)
- [Opening remarks - Business Roundtable - Miami, USA — Prime Minister of Australia (2026-12-13)](https://www.pm.gov.au/media/opening-remarks-business-roundtable-miami-usa)
- [G20 Summit, Miami, United States, 14–15 December 2026 — European Council / Council of the European Union](https://www.consilium.europa.eu/en/meetings/international-summit/2026/12/14-15/)
- [AI giants urged to deliver cyber-attacks 'solution' as world leaders arrive for G20 — The Guardian (2026-12-14)](https://www.theguardian.com/us-news/2026/dec/13/ai-leaders-g20-meeting-miami-cyberattacks)
- [Anthony Albanese tells AI business leaders they must be a solution to cyber-attacks, 'not an accelerant' — The Guardian (2026-12-13)](https://www.theguardian.com/world/2026/dec/13/anthony-albanese-tells-ai-business-leaders-they-must-be-a-solution-to-cyber-attacks-not-an-accelerant)
- [Carney in Miami for G20 summit hosted by Trump; pushes for AI safeguards — CTV News / The Canadian Press (2026-12-14)](https://www.ctvnews.ca/canada/article/carney-heading-to-miami-today-for-trumps-g20-summit-to-push-for-ai-safety/)
- [A second Vite backdoor: _sw_rpc hides an RPC endpoint inside dev servers and steals Claude Code, Codex and Antigravity logins — Lupovis (2026-12-13)](https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity)
- [Attackers Exploit Critical Vite Bug to Plant Backdoor Targeting Claude Code and Codex — The Hacker News (2026-12-14)](https://thehackernews.com/2026/12/attackers-exploit-critical-vite-bug-to.html)
- [Vite Flaw Exploited to Steal AI Coding Tool Logins — Infosecurity Magazine (2026-12-14)](https://www.infosecurity-magazine.com/news/vite-flaw-ai-coding-tool-logins/)
- [Known Exploited Vulnerabilities Catalog (CVE-2026-140097) — CISA (2026-12-11 / 마감 2026-12-14)](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [Nvidia invests $24 million in AI infrastructure unit of India's L&T — CNA / Reuters (2026-12-14)](https://www.channelnewsasia.com/business/nvidia-invests-24-million-in-ai-infrastructure-unit-indias-lt-6715476)

---

이 글은 공개 출처를 바탕으로 AI가 자동 생성한 초안을 검토해 발행했으며, 중요한 판단 전에는 연결된 원문을 확인해야 합니다.
