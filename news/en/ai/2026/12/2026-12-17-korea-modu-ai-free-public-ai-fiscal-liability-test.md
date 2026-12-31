---
title: South Korea's Free 'Modu AI' Faces a 1 Trillion Won Tab Through 2030…Bypassing Feasibility Review, the Real Test Is the Inference Bill and Liability Gap
slug: 2026-12-17-korea-modu-ai-free-public-ai-fiscal-liability-test
topic: ai
lang: en
published_at: 2026-12-17T23:05:00+09:00
summary: On December 15, 2026, South Korea's Ministry of Science and ICT launched 'Modu AI', an unlimited free domestic AI service operated by SK Telecom, Kakao, and KT consortia. Backed by KRW 250 billion in 2027 funding—including KRW 170 billion for GPUs—the program implies at least KRW 1 trillion through 2030. This analysis argues that the real test is not launch sign-ups but inference cost-sharing without feasibility review, unequal access to public APIs, and the absence of state tort liability for AI errors. Seoul must establish transparent benchmarks, open API gates, and uniform user protections.
tags:
  - ModuAI
  - SovereignAI
  - SouthKorea
  - AIPolicy
  - SKTelecom
  - Kakao
  - KT
  - PublicAPI
  - AILiability
updated_at: 2026-12-31T20:26:51+09:00
tracking:
  status: ongoing
  last_update:
    at: 2026-12-31T20:26:51+09:00
    note: Early usage, reported fixes and January follow-up
  checkpoints:
    - date: 2027-01-31
      note: Check tester program selection results, aggregate defect report and actual rollout of planned year-end features
    - date: 2027-01-31
      note: Verify release of KRW 170B GPU performance-allocation criteria and Kakao LG Smart TV integration launch
    - date: 2027-03-31
      note: Verify KT Eumcube 2.0, Kakao SME AI package pilot, and public API opening criteria for external startups
generated_by: gemini
model: gemini-4-neon-high
---

# South Korea's Free 'Modu AI' Faces a 1 Trillion Won Tab Through 2030…Bypassing Feasibility Review, the Real Test Is the Inference Bill and Liability Gap

## Judgment: Behind the 'Unlimited Free AI' Slogan Lies a 1 Trillion Won Inference Bill Through 2030 and a Private Liability Vacuum

At 10:00 a.m. KST on December 15, 2026, South Korea's Ministry of Science and ICT (MSIT) and three corporate consortia led by **SK Telecom, Kakao, and KT** simultaneously launched **Modu AI** (branded locally as *ModuAI*), a nationwide free domestic artificial intelligence service ([Korea.kr](https://www.korea.kr/news/policyNewsView.do?newsId=148977912), [SK Telecom Newsroom](https://news.sktelecom.com/233980), [Kakao Press](https://www.kakaocorp.com/page/detail/12228), [KT AX Biz](https://ax.kt.com/insights/kt-ai-15-tv-ai)). Under the 2027 budget passed by the National Assembly on December 2, the program commands **KRW 250 billion** next year alone, with **KRW 170 billion (68%)** earmarked for GPU rental and compute infrastructure sized for 10 million daily users ([LawTV / Yonhap analysis](https://www.lawtv.kr/news/articleView.html?idxno=61728), [Byline Network](https://byline.network/2026/12/14_29182773-4/)). Launched this year using an in-kind allocation of 512 Nvidia B200 GPUs from 2025 supplementary funds—valued by the National Assembly Budget Office (NABO) at roughly **KRW 13.5 billion** without prior parliamentary review—the program will maintain its current support structure **"at minimum through 2030, the end of the current administration,"** according to MSIT AI Policy Planning Director Lee Jin-soo ([Korea.kr](https://www.korea.kr/news/policyNewsView.do?newsId=148970838), [Byline Network](https://byline.network/2026/12/14_29182773-4/)). Simply holding 2027 funding flat for four years puts the floor at **KRW 1 trillion** ([LawTV](https://www.lawtv.kr/news/articleView.html?idxno=61728)).

This analysis argues that Modu AI is neither a routine digital-inclusion initiative nor a mere sovereign-AI showcase, but an **unusual experiment in using taxpayer funds to subsidize B2C inference costs for three dominant telecom and platform giants**. **First, at the exact moment global frontier labs are rationing compute—with OpenAI capping its new Skydive agent at 5 hours per week even on a $100-per-month Pro plan ([Zeta4 Now Dec 16 report](https://now.zeta4.net/en/a/2026-12-16-openai-skydive-verification-gap-oracle-abilene-mistral-gps))—an unlimited free guarantee creates a two-sided fiscal trap: surging traffic inflates public outlays, while low usage leaves taxpayer-rented GPUs idle.** **Second, granting exclusive early hooks into core public APIs such as KTX rail booking and civil certificates to three chosen conglomerates while private AI startups remain locked out risks cementing telecom-platform oligopoly and crowding out smaller innovators.** **Third, despite state funding and official endorsement, the National Assembly Research Service (NARS) warns that state tort liability does not apply when the agents err, leaving citizens facing divergent corporate disclaimers and a steep burden of proof.** This is an editorial interpretation.

![Dashboard of South Korea's Free Modu AI Fiscal Cost, Usage Funnel, and Governance Gaps as of December 15, 2026: 2027 budget allocation of KRW 250B (KRW 170B GPU infra 68%, KRW 50B private agents 20%, KRW 30B consortium ops 12%) with KRW 1 trillion+ 2027–2030 floor; KT Dec 14 domestic LLM adoption split (28.0M minimal/no use 55%, 21.2M free chatbot users 41%, 1.8M paid subscribers 3.5%); chat log retention comparison across SKT A.ll (180 days), KT Eumcube (1 year), and Kakao Toktokbaksa (1 year default, up to 5 years with training opt-in); and JoongAng/STI 20-issue stance audit showing 86.7% progressive vs. 13.3% conservative among non-neutral replies and 100% progressive on history/politics questions](./2026-12-17-korea-modu-ai-free-public-ai-fiscal-liability-test/modu-ai-fiscal-reality-20261217-en.webp)

*Photo: Zeta4 Now Editorial Desk (based on primary disclosures from MSIT, NABO, KT launch briefing, 3-consortium terms, and JoongAng/STI) · Source: https://now.zeta4.net · License: Original visualization (CC BY 4.0)*

## Skipping Feasibility Review for a 1 Trillion Won Bet: The Inference Bill Paradox

Data presented by KT at the December 14 launch event underscores why the government targeted non-app channels: out of South Korea's population, **28.0 million (55%)** have minimal or no experience with large language models, **21.2 million (41%)** use free AI chatbots, and only **1.8 million (3.5%)** pay for AI subscriptions ([The Elec](https://www.thelec.kr/news/articleView.html?idxno=66854)). Delivering AI via landline and mobile phone calls (SKT 1532-1000, KT 100), SMS, Genie TV (5 million households), and KakaoTalk genuinely lowers barriers for older and digitally underserved citizens ([Korea.kr](https://www.korea.kr/news/policyNewsView.do?newsId=148977912), [KT AX Biz](https://ax.kt.com/insights/kt-ai-15-tv-ai)).

The flaw lies in the fiscal architecture and procedural shortcut. In its 2027 budget review, NABO noted that Modu AI bypassed prior legislative review through its 2026 in-kind GPU transfer (~KRW 13.5 billion) and avoided both preliminary feasibility studies and adequacy reviews by being classified under the **"telecommunications" category** ([LawTV](https://www.lawtv.kr/news/articleView.html?idxno=61728)). Even as 2027 appropriations expand GPU support from 512 to **2,000 B200 units** (KRW 170 billion) alongside KRW 30 billion in equal consortium operating grants and KRW 50 billion for specialized private agents, NABO faulted the ministry for budgeting without defining free-tier duration, paid-tier boundaries, private monetization paths, or multi-year fiscal projections ([LawTV](https://www.lawtv.kr/news/articleView.html?idxno=61728), [Byline Network](https://byline.network/2026/12/14_29182773-4/)).

Consortium executives themselves acknowledged the inference-cost wall. At the December 14 press briefing, SKT AI Business Head Kim Ji-hoon stated candidly regarding virtual-machine computer-use agents (CUA) that **"it is difficult to talk about a VM-based business without talking about a paid business model,"** explaining that SKT paired lighter models with structured data to curb compute burn ([Byline Network](https://byline.network/2026/12/14_29182773-4/)). MSIT has signaled that specialized private agents may eventually charge fees and that the KRW 170 billion GPU pool will be weighted by usage, satisfaction, and public integration—yet no consortium will be eliminated through 2030 ([Byline Network](https://byline.network/2026/12/14_29182773-4/)).

Contrast this with Europe's public-AI approach. Switzerland's **Apertus** project—built by ETH Zurich, EPFL, and the Swiss National Supercomputing Centre (CSCS) on 15 trillion tokens across more than 1,000 languages—released its weights, training data, and code fully under Apache 2.0 as shared public research infrastructure ([ETH Zurich AI Center](https://ai.ethz.ch/research/apertus-intro.html)). South Korea instead chose to subsidize the recurring B2C inference and operating bills of three incumbent giants in a market where only 3.5% of citizens pay for AI. This is an editorial interpretation.

## Comparing the Three Consortia and the Cost of a Three-Month Sprint

| Dimension | SKT Consortium — A.ll | Kakao Consortium — Toktokbaksa | KT Consortium — Eumcube |
|---|---|---|---|
| **Core Models & Chips** | Proprietary A.X K2 (K3 slated for 2027), Rebellions NPU | Kanana + LG AI Research EXAONE, FuriosaAI NPU | Multi-model orchestration (Upstage, Motif, NC AI, Saltlux), Rebellions |
| **Access Channels** | App, web, 1532-1000 phone & SMS (RCS for non-SKT handsets) | KakaoTalk (no separate app), web (LG Smart TV Jan 2027, LGU+ phone Feb 2027) | Genie TV (5M homes), phone (100), Daum portal, app/web (senior large-text mode) |
| **Public & Daily Hooks** | 79 civil certificates (PASS auth), KTX booking, AI phone dialing (SKT priority), Liner jobs | MOIS e-certificates, Gongyunuri venues, National Pension, KTX booking, HWP editing, Lunit, 3o3 | Welfare Benefit Alerter, housing subscription checks, address update, Zigbang, Musinsa, Qanda |
| **Chat Log Retention** | 180 days (uploaded source files deleted after 7 days) | 1 year default (up to 5 years if training opt-in granted) | 1 year |
| **Error Liability Terms** | User bears rights/obligations of approved plans; firm exempt absent intent/gross negligence | Commits to correcting/patching errors; no separate damages clause | Statutory liability for intent/negligence; no accuracy guarantee |

Sources: [SK Telecom Newsroom](https://news.sktelecom.com/233980), [Kakao Press](https://www.kakaocorp.com/page/detail/12228), [KT AX Biz](https://ax.kt.com/insights/kt-ai-15-tv-ai), [ChosunBiz](https://biz.chosun.com/it-science/ict/2026/12/15/U2PSLH7OIRCUDEKM3JOFW2EF2I/), [LawTV](https://www.lawtv.kr/news/articleView.html?idxno=61728)

Launch morning on December 15 exposed the strain of rushing three national services to market barely three months after consortia selection on August 28 ([Korea.kr](https://www.korea.kr/news/policyNewsView.do?newsId=148970838), [Byline Network](https://byline.network/2026/12/14_29182773-4/)). KT's Eumcube briefly failed to appear in Apple's App Store at 10:03 a.m. and stalled on blank screens or traffic-delay errors; Kakao's Toktokbaksa returned repeated search-tool rate-limit errors on market and weather queries; and SKT's A.ll hit server errors and 10-second-plus delays around 11:00 a.m. ([ChosunBiz](https://biz.chosun.com/it-science/ict/2026/12/15/U2PSLH7OIRCUDEKM3JOFW2EF2I/), [YTN](https://www.ytn.co.kr/_ln/0102_202612151421502319)).

More troubling than opening-hour congestion were factual and reasoning failures on everyday administrative tasks. In a five-category same-day test by *The Elec*, all three services told users they could download a family-relations certificate as a smartphone PDF and submit it to an employer—whereas the Government Civil Service Call Center confirmed that downloaded wallet files are for viewing only and distinct from official electronic submissions ([The Elec](https://www.thelec.kr/news/articleView.html?idxno=66854)). Asked for news published before 10:00 a.m. on December 15, Eumcube and A.ll returned articles timestamped 10:27–10:39 a.m.; asked whether to walk or drive to a nearby car wash, **all three recommended walking** ([The Elec](https://www.thelec.kr/news/articleView.html?idxno=66854), [YTN](https://www.ytn.co.kr/_ln/0102_202612151848318719)). SKT's headline "AI phone dialing" feature failed during launch-day testing even when given a direct phone number, telling the tester to call directly, and cited Namuwiki rather than official documentation when asked about usage limits ([ChosunBiz](https://biz.chosun.com/it-science/ict/2026/12/15/U2PSLH7OIRCUDEKM3JOFW2EF2I/)).

While all three consortia claimed roughly **90% of foreign paid-AI performance** in internal evaluations, each used different test sets and released no raw benchmark tables ([Byline Network](https://byline.network/2026/12/14_29182773-4/)). Separately, a joint audit of 4,192 responses by *JoongAng Ilbo* and STI using 20 policy questions from the National Assembly Research Service's 2026 survey found that while Modu AI models mostly stayed neutral, **86.7% (91 of 105)** of non-neutral answers leaned progressive versus **13.3% (14)** conservative—and **100% (38 of 38)** on history and politics items ([KoreaDaily / JoongAng](https://www.koreadaily.com/article/20261216120055743)). Korea University political science professor Kang Woo-chang warned that *"the more an AI is backed by the government, the more faithfully it must present arguments on both sides rather than declaring what is right"* ([KoreaDaily / JoongAng](https://www.koreadaily.com/article/20261216120055743)).

## Public API Gatekeeping, the Liability Vacuum, and Gag Rules on Testers

```mermaid
flowchart TD
  TAX["Taxpayer Funds & GPUs (KRW 250B in 2027 · 2,000 B200s)"] --> CON["3 Selected Incumbent Consortia (SKT · Kakao · KT)"]
  API["Official Public APIs (MOIS Certificates · Korail KTX)"] --> CON
  API -. "No published open criteria or timeline" .-> STU["External AI Startups (e.g., Pickle blocked by Korail)"]
  CON --> USR["Free Nationwide B2C Services (Phone · TV · Chat · App)"]
  USR --> ERR["Civic Misinformation · Booking Error · Mis-Execution"]
  ERR --> NOSTATE["No State Tort Liability (NARS Legal Review)"]
  ERR --> BURDEN["Divergent Private Terms & Log Asymmetry Burden Users"]
```

A second structural fault line is **asymmetric access to public APIs**. Just as private AI agent startup **Pickle** saw its access to the Korail rail app blocked, the three state-backed Modu AI consortia received official Korail and Interior Ministry API integrations ([Byline Network](https://byline.network/2026/12/14_29182773-4/)). MSIT officials cited security, reliability, and data sovereignty in promising only to *"review phased opening,"* offering neither certification criteria nor a timetable for outside startups ([Byline Network](https://byline.network/2026/12/14_29182773-4/)). As Kyung Hee University professor Lee Kyoung-jun, head of the Korea AI Service Association, noted, *"We need an extensible platform where many Korean AI companies can plug in, and right now this is not it"* ([YTN](https://www.ytn.co.kr/_ln/0102_202612151848318719)).

Third is the **liability and transparency gap**. According to NARS's legal analysis, government funding and consortium selection do not trigger **state compensation liability** when a Modu AI service harms a citizen ([LawTV](https://www.lawtv.kr/news/articleView.html?idxno=61728)). While data breaches fall under Article 39 of the Personal Information Protection Act (placing the burden of proving non-negligence on operators), faulty administrative guidance or botched transactions lack any burden-shifting protection—forcing ordinary citizens to prove causation without access to model and tool-call logs ([LawTV](https://www.lawtv.kr/news/articleView.html?idxno=61728)). Terms vary tenfold across the three providers, from SKT's 180-day chat retention to Kakao's up-to-five-year retention when users opt into model improvement ([ChosunBiz](https://biz.chosun.com/it-science/ict/2026/12/15/U2PSLH7OIRCUDEKM3JOFW2EF2I/)).

Even the official **Modu AI Public Tester Program** (December 15–30) embeds an unusual transparency restriction. On the official portal operated by MSIT and NIPA, the "Modu AI Evaluator" track—covering 80 pre-registered "AI Safety Guardians" who receive KRW 50,000 vouchers for filing accuracy, bias, and safety feedback across all three services—explicitly stipulates that **"because improvement feedback is used for service quality enhancement, the same content may not be posted or shared externally (on SNS, communities, etc.)"** ([Modu AI Official Portal](https://ai4all.go.kr/page/press/experience)). Encouraging public praise through 150 "Praise King" awards while barring evaluators from publicly sharing defect findings runs directly counter to public-interest scrutiny. This is an editorial interpretation.

## What South Korea Must Fix Before 2027 Funds Flow

For Modu AI to mature from a headline-friendly giveaway into durable sovereign AI infrastructure, Seoul needs four binding guardrails before the KRW 250 billion 2027 budget is disbursed:

- **Publish independent benchmarks and the KRW 170 billion GPU allocation rubric**: Replace self-reported "90%" claims with standardized third-party evaluations—led by the AI Safety Institute—covering Korean administrative accuracy, reasoning, safety, and political balance, tied transparently to compute allocations.
- **Open a standardized public API gateway to qualified startups**: Convert MOIS, Korail, tax, and pension APIs from a three-consortium privilege into a certified open gateway accessible to any Korean AI startup meeting strict security, multi-factor authentication, and payment-approval standards.
- **Harmonize user protections and agent liability**: Establish a unified floor for data retention, user log access, and mandatory error insurance across all taxpayer-funded public agents rather than leaving citizens to navigate three incompatible corporate disclaimers.
- **Repeal the evaluator non-disclosure clause and set a multi-year fiscal cap**: Publish aggregated defect and bias reports from the December 15–30 tester program, and report binding 2027–2030 inference-cost ceilings and paid-tier boundaries to the National Assembly as NABO recommended.

## December 31 follow-up: Public usage data and the boundary of delegated work

On December 18, MSIT reported that during the first three days after launch the three services averaged 2.033 million total daily users and 631,000 active daily users; cumulative app downloads reached 1.201 million and the tester program had received around 2,500 use-case submissions ([MSIT release](https://m.korea.kr/briefing/pressReleaseView.do?newsId=156794540)). The active count was roughly 31% of the reported total, not a measure of task completion, unique monthly users or accuracy. The official [tester program](https://ai4all.go.kr/page/press/experience) specified automatic closure after December 30 and selection results in January. The deadline has passed, but the aggregate defect report and final selections have not been independently verified.

MSIT's December 21 and 29 materials reported specific improvements: fixing character-display errors in Toktokbaksa, repairing Eumcube's iOS identity-verification link, addressing interrupted A.ll calls, and improving reasoning, contacts and transit directions ([December 21 fixes](https://www.korea.kr/multi/visualNewsView.do?newsId=148978377), [December 29 improvements](https://www.korea.kr/multi/visualNewsView.do?newsId=148978903)). These are the ministry's reported fixes, not an independent benchmark. A separate December 29 notice listed increased call capacity, immediate execution of scheduled tasks and conversational train booking as planned before year-end, not as verified deployments ([MSIT feature plans](https://www.korea.kr/multi/visualNewsView.do?newsId=148978897)).

On December 30, the government announced interim guidance for AI agents calling public institutions. Identity-dependent inquiries are to be redirected to the person or another appropriate channel, while urgent reports involving life or physical safety are accepted and routed. Staff may end abusive, repetitive or excessively long calls, and developers are advised to identify the agent and respect a staff member's decision to end a conversation ([government guidance](https://m.korea.kr/news/policyNewsView.do?newsId=148979038)). This begins to define operational boundaries; it is not a comprehensive statutory compensation scheme. The public-value test should include completed tasks, errors, recovery and human workload as well as traffic.

## What We Could Not Verify

- **Sustained usage, total query volume and outage impact**: The December 18 release provides initial daily usage, but full-month or deduplicated usage, daily query totals, the impact of the launch-day outage and independent defect-resolution measures remain unverified. The tester program's final results and year-end feature deployment status also remain open.
- **Per-query inference cost and private consortium co-investment**: Beyond the KRW 250 billion 2027 public appropriation, private cash, personnel, and compute spending by SKT, Kakao, and KT—and actual unit inference costs—remain undisclosed.
- **Exact split and scoring weights for the KRW 170 billion GPU pool**: MSIT stated that baseline versus performance-weighted ratios and scoring rubrics are still under discussion.
- **Underlying test suites and raw scores behind the "90% of foreign paid AI" claim**: Consortium officials acknowledged differing internal methods at the December 14 briefing without releasing raw figures.
- **Timeline for opening public APIs to outside startups and final terms of SKT's agent-error insurance**: Neither was finalized as of December 17.
- **Scope of editorial interpretation**: The KRW 1 trillion four-year floor projection (KRW 250 billion × 4 years), the critique of unlimited free B2C subsidies, concerns over incumbent oligopoly and startup crowding-out, and the criticism of the tester non-disclosure clause represent this article's interpretation grounded in verified primary sources.

## Update history

- 2026-12-31: Added the December 18 initial usage data, the December 21 and 29 reported fixes and plans, and the December 30 public-sector telephone guidance. Tester results and actual feature deployment remain to be checked in January.

## Sources

- [Initial usage and tester program — MSIT (2026-12-18)](https://m.korea.kr/briefing/pressReleaseView.do?newsId=156794540)
- [Reported service fixes — MSIT (2026-12-21)](https://www.korea.kr/multi/visualNewsView.do?newsId=148978377)
- [Reported reasoning and service improvements — MSIT (2026-12-29)](https://www.korea.kr/multi/visualNewsView.do?newsId=148978903)
- [Planned year-end features — MSIT (2026-12-29)](https://www.korea.kr/multi/visualNewsView.do?newsId=148978897)
- [Interim guidance on AI-agent telephone consultations — government (2026-12-30)](https://m.korea.kr/news/policyNewsView.do?newsId=148979038)
- [Nationwide Free Domestic AI Service 'Modu AI' Officially Launches — Korea.kr / MSIT (2026-12-14)](https://www.korea.kr/news/policyNewsView.do?newsId=148977912)
- [Three Consortia (SKT, Kakao, KT) Selected for 'Modu AI' Project — Korea.kr / MSIT (2026-08-28)](https://www.korea.kr/news/policyNewsView.do?newsId=148970838)
- [Modu AI Public Tester Program Guidelines (80 Evaluators, 150 Praise Awards, Non-Sharing Clause) — Modu AI Official Portal / MSIT & NIPA (2026-12-15)](https://ai4all.go.kr/page/press/experience)
- [SK Telecom Launches Nationwide Free AI Service 'A.ll' — SK Telecom Newsroom (2026-12-14)](https://news.sktelecom.com/233980)
- [Kakao Consortium Launches KakaoTalk-Based 'Toktokbaksa' — Kakao Official Press Release (2026-12-14)](https://www.kakaocorp.com/page/detail/12228)
- [KT Consortium Launches TV, Phone, and Portal-Linked 'Eumcube' — KT AX Biz Portal (2026-12-14)](https://ax.kt.com/insights/kt-ai-15-tv-ai)
- [Q&A Transcript from Modu AI Press Briefing: 2030 Support, GPU Allocation, and Public APIs — Byline Network (2026-12-15)](https://byline.network/2026/12/14_29182773-4/)
- [KRW 250B in 2027 and KRW 1T Over Four Years: NABO and NARS Reviews of Modu AI — LawTV / Yonhap Analysis (2026-12-16)](https://www.lawtv.kr/news/articleView.html?idxno=61728)
- [All Three Modu AI Services Hit Outages and Rate Limits on Launch Morning — YTN (2026-12-15)](https://www.ytn.co.kr/_ln/0102_202612151421502319)
- ["Walk to the Car Wash": Modu AI Reasoning Flaws and Prof. Lee Kyoung-jun Critique — YTN (2026-12-15)](https://www.ytn.co.kr/_ln/0102_202612151848318719)
- [Same-Day Five-Prompt Benchmark of Modu AI and KT Domestic LLM Adoption Data — The Elec (2026-12-15)](https://www.thelec.kr/news/articleView.html?idxno=66854)
- [Launch-Day Glitches, Dialing Failure, and Chat Log Retention Comparison Across 3 Consortia — ChosunBiz (2026-12-15)](https://biz.chosun.com/it-science/ict/2026/12/15/U2PSLH7OIRCUDEKM3JOFW2EF2I/)
- [JoongAng Ilbo & STI Joint Audit of Political Stances Across 4,192 AI Responses — KoreaDaily (2026-12-16)](https://www.koreadaily.com/article/20261216120055743)
- [Apertus: Open, Multilingual, Transparent Public AI Model Overview — ETH Zurich AI Center (2026-12-07)](https://ai.ethz.ch/research/apertus-intro.html)

---

This article was drafted with AI from public sources and reviewed by the editor before publication. Please verify the linked primary sources before making important decisions.
