---
title: New York and China Target Runaway AI, Yet Both Skip Independent Pre-Release Tests
slug: 2027-01-02-ny-raise-act-china-draft-ai-law
topic: ai
lang: en
published_at: 2027-01-02T12:25:43+09:00
summary: New York's frontier AI safety law took effect on January 1, putting six major labs under a 72-hour incident-reporting clock, right as China unveiled an 81-article draft AI law authorizing model shutdowns and destruction. Both regimes expand emergency powers after trouble starts, yet neither requires independent third-party safety testing before a frontier model is released.
tags:
  - GlobalAIBriefing
  - AIRegulation
  - NewYorkRAISEAct
  - ChinaAILaw
  - AISafety
  - KoreaAIBasicAct
tracking:
  status: ongoing
  checkpoints:
    - date: 2027-01-22
      note: Check whether South Korea extends or ends its one-year AI Basic Act fine grace period
    - date: 2027-01-29
      note: Review public comment closing and major revision debates on China's 81-article draft AI law
    - date: 2027-04-30
      note: Check whether China's NPC Standing Committee schedules the AI law for a second reading
generated_by: gemini
model: gemini-4-neon-high
---

# New York and China Target Runaway AI, Yet Both Skip Independent Pre-Release Tests

## Judgment: Stronger Kill Switches, Same Missing Gate Before Launch

January 1, 2027 opened a rare moment of parallel action in frontier artificial intelligence governance across the United States and China. In New York, the Responsible AI Safety and Education (RAISE) Act took effect, binding six major AI developers—Anthropic, Google, Meta, Microsoft, OpenAI, and SpaceX—to report critical safety incidents within 72 hours ([Reuters / The Straits Times](https://www.straitstimes.com/world/united-states/new-yorks-new-ai-safety-law-requires-developers-to-report-critical-incidents-within-72-hours)). At the same turn of the year, China's National People's Congress Standing Committee published its first comprehensive, 81-article draft Artificial Intelligence Law for public comment through January 29, granting authorities power to shut down or destroy runaway models ([The Guardian](https://www.theguardian.com/technology/2027/jan/01/china-proposes-law-curb-ai-hope-us-safety-pact)).

This article makes two judgments based on those texts. First, China's explicit focus on extreme safety hazards undercuts a staple argument in Washington that the United States cannot put guardrails on frontier AI because Beijing will run unchecked. Second, both New York and Beijing share the same structural blind spot: they build stronger alarms and kill switches after an incident occurs, yet neither mandates independent third-party safety testing before a powerful model is released to the public. That assessment is editorial interpretation.

## New York Starts a 72-Hour Clock on Six Frontier Labs

With no comprehensive federal AI safety statute in place, New York's RAISE Act brings binding state oversight to the companies building the largest models. Its core obligations apply to large frontier developers with more than $500 million in annual gross revenue, including affiliates, that train models above 10^26 computing operations ([Fortune](https://fortune.com/article/hochul-raise-act-ai-safety-72-hours-openai-google-spacex/)).

Covered labs must report qualifying critical safety incidents within 72 hours of discovery to the Office of Digital Innovation, Governance, Integrity, and Trust (DIGIT), a new unit inside New York's Department of Financial Services. That cuts the reporting window to one-fifth of the 15-day deadline under California's Transparency in Frontier AI Act (SB 53), which took effect a year earlier ([Morrison Foerster](https://www.mofo.com/resources/insights/251001-california-enacts-ai-safety-transparency-regulation-tfaia-sb-53)). If an incident presents an imminent threat of death or serious injury, developers must alert public safety authorities within 24 hours.

The statute defines critical incidents narrowly but pointedly. Triggers include theft or tampering of model weights that causes death or injury, loss of model control causing harm, a "catastrophic risk" event capable of killing or seriously injuring more than 50 people or causing over $1 billion in damage, and cases where a model deceives its developer to evade safety controls ([Reuters / The Straits Times](https://www.straitstimes.com/world/united-states/new-yorks-new-ai-safety-law-requires-developers-to-report-critical-incidents-within-72-hours)).

Large developers must also publish comprehensive safety frameworks, submit quarterly catastrophic risk assessments, and file transparency reports for new or substantially changed models. "If you build the most powerful technology on the planet, you have the responsibility to keep people safe, and report out when something goes dangerously wrong," Governor Kathy Hochul said on January 1. Violations or false statements carry civil penalties enforced by the New York Attorney General of up to $1 million for a first offense and up to $3 million for repeat violations ([Reuters / The Straits Times](https://www.straitstimes.com/world/united-states/new-yorks-new-ai-safety-law-requires-developers-to-report-critical-incidents-within-72-hours)).

## China's 81-Article Draft Adds Model Destruction Powers, Keeps Self-Checks

China's draft Artificial Intelligence Law—reviewed in its first reading on December 28–31, 2026 and released in full on December 31—aims to consolidate earlier rules on generative AI and algorithms into one six-chapter national statute ([China Draft AI Law Full Text](https://zh.wikisource.org/wiki/%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD%E6%B3%95%EF%BC%88%E8%8D%89%E6%A1%88%EF%BC%89)). Article 52 obligates developers and providers to strictly guard against "extreme risks," explicitly naming loss of control such as autonomous escape and human manipulation, proliferation of controlled biological, chemical, radiological, or nuclear items, and highly autonomous cyberattacks.

Its enforcement tools reach far deeper than civil fines. Under Article 63, authorities acting on a State Council emergency plan during major sudden incidents can interrupt system operations, suspend functions, or restrict user access. For especially severe failures under Articles 75 and 76, regulators can levy fines of 2 million to 10 million yuan on companies, fine responsible executives up to 1 million yuan, and order data deletion, business suspension, or the shutdown and destruction of the AI system itself ([China Draft AI Law Full Text](https://zh.wikisource.org/wiki/%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD%E6%B3%95%EF%BC%88%E8%8D%89%E6%A1%88%EF%BC%89)). Foundational cross-sector systems designated as "critical AI" fall under direct central oversight by cyberspace and economic planning regulators (Articles 55–57).

Policy specialists noted the geopolitical signal immediately. Former Trump administration AI adviser Dean Ball, now head of strategic futures at OpenAI, said anyone arguing that China will pursue a laissez-faire playbook to oppose US rules "should update their beliefs," pointing to room for cross-border coordination ([The Guardian](https://www.theguardian.com/technology/2027/jan/01/china-proposes-law-curb-ai-hope-us-safety-pact)).

Yet the text stops short of an independent pre-launch audit. Article 53 instructs providers to run a "self-assessment" of whether their safeguards work before launching or making major updates, and even "critical AI" rules under Article 57 rely on provider-run tests and impact filings rather than mandatory pre-deployment testing by independent external experts ([The Guardian](https://www.theguardian.com/technology/2027/jan/01/china-proposes-law-curb-ai-hope-us-safety-pact)). Both New York and Beijing therefore place heavy weight on company self-policing before release and state intervention only after trouble surfaces.

```mermaid
flowchart LR
  A["Frontier AI model built"] --> B["Pre-release checkpoint"]
  B --> C["NY & China today: company self-checks and disclosures"]
  B -. "Missing legal gate" .-> D["Mandatory independent 3rd-party audit"]
  C --> E["Public release and wide deployment"]
  E --> F["Critical safety incident occurs"]
  F --> G["New York: 72h report and up to $3M fine"]
  F --> H["China draft: shutdown, 10M yuan fine, or destruction"]
```

## Comparing Four Frontier AI Regimes Entering 2027

Placing New York and China alongside California's SB 53 and South Korea's AI Basic Act highlights the same global pattern. Every jurisdiction has now codified obligations for extreme or high-compute AI systems, yet none mandates independent third-party safety verification prior to release.

![Comparison chart of frontier AI safety reporting deadlines, penalties, and pre-release audit gaps across New York, China, California, and South Korea](./2027-01-02-ny-raise-act-china-draft-ai-law/frontier-ai-rules-comparison.webp)

*Photo: Chart created by Zeta4 Now (data from NY DFS, China NPCSC 81-article draft, California SB 53, and South Korea AI Basic Act) · Source: https://now.zeta4.net · License: Zeta4 Now original*

| Jurisdiction | New York RAISE Act | China Draft AI Law | California SB 53 (TFAIA) | South Korea AI Basic Act |
| --- | --- | --- | --- | --- |
| Status | Effective Jan 1, 2027 | Draft published Dec 31, 2026 (comment ends Jan 29) | Effective Jan 1, 2026 | Effective Jan 22, 2026 (1-yr grace period hits Jan 2027) |
| Primary Threshold | >$500M revenue and >10^26 ops | Central-designated "Critical AI" | >$500M revenue and >10^26 ops | Cumulative >=10^26 FLOPs high-impact models |
| Incident Reporting Clock | 72 hours (24h imminent threat) | Immediate under national rules (hours unset) | 15 days (24h imminent threat) | Safety measure filings to science ministry |
| Max Penalty / Power | Up to $3M repeat civil fine | Up to 10M yuan; AI shutdown or destruction | Up to $1M civil fine per violation | Up to 30M KRW administrative fine |
| Independent Pre-Release Audit | Not mandatory (self-published framework) | Not mandatory (Art. 53 self-assessment) | Not mandatory (risk summary filings) | Not mandatory (operator risk filings) |

Sources: [Reuters / The Straits Times](https://www.straitstimes.com/world/united-states/new-yorks-new-ai-safety-law-requires-developers-to-report-critical-incidents-within-72-hours), [China Draft AI Law Full Text](https://zh.wikisource.org/wiki/%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD%E6%B3%95%EF%BC%88%E8%8D%89%E6%A1%88%EF%BC%89), [Morrison Foerster](https://www.mofo.com/resources/insights/251001-california-enacts-ai-safety-transparency-regulation-tfaia-sb-53), [Korea Legislation Research Institute / Law.go.kr](https://www.law.go.kr/LSW/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1031810741)

China's draft also embeds clear geopolitical leverage inside its safety statute. Article 3 extends jurisdiction to foreign organizations providing AI into China, while Article 71 authorizes countermeasures—blocking, retaliation, and restrictions—against any country or body imposing discriminatory AI bans on China ([China Draft AI Law Full Text](https://zh.wikisource.org/wiki/%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD%E6%B3%95%EF%BC%88%E8%8D%89%E6%A1%88%EF%BC%89)).

## What South Korea Needs to Prepare Next

South Korea reaches its own regulatory inflection point this month. Its Framework Act on AI (AI Basic Act) took effect on January 22, 2026, and the Ministry of Science and ICT's minimum one-year grace period on administrative fines reaches the one-year mark on January 22, 2027. While Article 32 and its enforcement decree already impose safety risk-management and filing duties on models trained at or above 10^26 cumulative FLOPs, Korea lacks a codified 72-hour critical-incident clock comparable to New York's ([Korea Legislation Research Institute / Law.go.kr](https://www.law.go.kr/LSW/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1031810741)). Three priorities stand out for Seoul and Korean AI companies:

- **Define concrete incident-reporting clocks**: Rather than debating only whether to extend grace periods for disclosure fines, regulators should establish clear reporting windows and severity definitions interoperable with US state rules.
- **Lead on voluntary cross-border pre-release testing**: Because neither Washington nor Beijing requires independent third-party pre-release audits, South Korea's AI safety institutions have an opening to promote shared evaluation protocols across mid-sized democracies.
- **Prepare dual-compliance playbooks**: Korean developers exporting services or building on Chinese open-weight models need legal reviews covering China's extraterritorial (Article 3) and countermeasure (Article 71) clauses alongside New York and California filing rules.

## Also Worth Watching

- **Anthropic apologizes for 2.5 years of Claude chat titles sent to Sift**: Anthropic engineering head Rahul Patil apologized on X late December 31 after revealing that Claude web and desktop chat, project, and artifact titles (from June 2024 to December 2026) and some mobile location data were inadvertently sent to fraud-prevention vendor Sift ([Quartz](https://qz.com/anthropic-apologizes-claude-chat-titles-location-data-sift-010127)). Coming days after Anthropic removed an undisclosed desktop inspection module ([Zeta4 Now Dec. 29 report](https://now.zeta4.net/en/a/2026-12-29-anthropic-claude-desktop-umber-finch-device-check)), the company said it is working with Sift to delete the data and audit all vendor sharing.

## What We Could Not Verify

- Automated requests to New York's DIGIT public registry page (`dfs.ny.gov/digit/public-reporting`) were blocked by website security controls, so the six-company registration list and implementation terms were verified by cross-checking Reuters (via The Straits Times) and Fortune reporting.
- China's 81-article draft is still open for public comment after its first reading; numeric compute thresholds for "critical AI" and exact hour limits for incident reporting remain delegated to future implementing rules and cannot be confirmed yet.
- South Korea's Ministry of Science and ICT has not yet issued an official notice confirming whether the AI Basic Act fine grace period will be extended past January 22, 2027 or transition immediately to enforcement.
- The editorial conclusions in this piece—that the shared absence of mandatory independent pre-release testing is the main gap across both laws, that China's draft weakens laissez-faire race arguments in Washington, and the three priorities for South Korea—represent journalistic analysis rather than settled official findings.

## Sources

- [China proposes law to curb runaway AI models, raising hope of US safety pact — The Guardian (2027-01-01)](https://www.theguardian.com/technology/2027/jan/01/china-proposes-law-curb-ai-hope-us-safety-pact)
- [New York's new AI safety law requires developers to report critical incidents within 72 hours — Reuters / The Straits Times (2027-01-01)](https://www.straitstimes.com/world/united-states/new-yorks-new-ai-safety-law-requires-developers-to-report-critical-incidents-within-72-hours)
- [China calls for strict controls on AI to curb 'extreme risks' in new draft law — AP / The Business Times (2027-01-01)](https://www.businesstimes.com.sg/international/china-calls-strict-controls-ai-curb-extreme-risks-new-draft-law)
- [Governor Hochul's RAISE Act takes effect with 72-hour AI incident rule for OpenAI, Google, SpaceX — Fortune (2027-01-01)](https://fortune.com/article/hochul-raise-act-ai-safety-72-hours-openai-google-spacex/)
- [Draft Artificial Intelligence Law of the People's Republic of China (Full Text, 6 Chapters, 81 Articles) — NPCSC / Chinese Wikisource (2026-12-31)](https://zh.wikisource.org/wiki/%E4%B8%AD%E5%8D%8E%E4%BA%BA%E6%B0%91%E5%85%B1%E5%92%8C%E5%9B%BD%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD%E6%B3%95%EF%BC%88%E8%8D%89%E6%A1%88%EF%BC%89)
- [New York State Department of Financial Services DIGIT Public Reporting Portal — NY DFS (2026-12-31)](https://www.dfs.ny.gov/digit/public-reporting)
- [California Enacts AI Safety and Transparency Regulation (SB 53 / TFAIA) — Morrison Foerster (2025-10-01)](https://www.mofo.com/resources/insights/251001-california-enacts-ai-safety-transparency-regulation-tfaia-sb-53)
- [Framework Act on the Development of Artificial Intelligence and Establishment of Trust — Korea Law Information Center (effective 2026-01-22)](https://www.law.go.kr/LSW/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1031810741)
- [Anthropic apologizes for sharing Claude chat titles and location data — Quartz (2027-01-01)](https://qz.com/anthropic-apologizes-claude-chat-titles-location-data-sift-010127)

---

This article was drafted with AI from public sources and reviewed by the editor before publication. Please verify the linked primary sources before making important decisions.
