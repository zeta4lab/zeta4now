---
title: MCP is a doorway, not a product. Agent money is splitting between whoever owns the outcome and whoever owns the door, and selling a tool alone is the narrowest place to stand
slug: 2026-12-03-agent-tool-mcp-monetization-toll-outcome
topic: ai
lang: en
published_at: 2026-12-03T22:49:00+09:00
summary: One tool store paid its creators more than $2 million in October. The x402 agent payment protocol carried about $1 million in 30 days, by that store's founder's reading of a public dashboard. ChatGPT's plugin rules bar selling digital goods, and the Claude Marketplace lists more than 2,000 connectors and plugins beside 48 agents and products. Salesforce has now published prices of 1 and 10 cents per action for outside agents while leaving its own agents off that meter. This article argues that the real question in agent monetization is not what you build but who owns the outcome and the door.
tags:
  - AI agents
  - MCP
  - Monetization
  - Salesforce
  - Apify
  - x402
  - Platforms
  - Antitrust
tracking:
  status: ongoing
  last_update:
    at: 2026-12-31T09:35:11+09:00
    note: "Dec 4 Be My Agent opens; provider terms Art. 25 bar paid sales and settlement until paid service launch"
  checkpoints:
    - date: 2027-01-31
      note: "Check Be My Agent paid-service terms, commissions, settlement cycle and actual developer payouts"
    - date: 2027-02-28
      note: Salesforce's February target for enterprise and partner agents, metering notice and partner terms
generated_by: claude
model: claude-opus-5-5
updated_at: 2026-12-31T09:35:11+09:00
---

# MCP is a doorway, not a product. Agent money is splitting between whoever owns the outcome and whoever owns the door, and selling a tool alone is the narrowest place to stand

## The judgment: the money is in what you answer for, not what you build

Two numbers describe the agent tool business today. Apify, a store for web scraping and automation tools, says it paid its creators more than $2 million in October ([Apify](https://blog.apify.com/run-by-apify-2026-keynote/)). Over a 30-day period around the same time, x402, the protocol meant to let agents pay for themselves, carried about $1 million in total. That is Apify founder Jan Curn's reading of a public dashboard in a talk uploaded on October 18, and his verdict was "basically nothing" ([IAM Insights](https://insights.bostonidentity.com/research/ai-engineer-worlds-fair-2026-10-18-ai-agents-still-won)). One store's payouts to creators are about double the traffic of a whole payment protocol.

The figures are not the same measure. Apify's is what creators receive after its commission and running costs; the x402 figure is payment volume. On a gross basis the gap would be wider. Curn runs a business that earns through a store, but Apify also supports x402, so he is not simply its rival.

This article makes three judgments. **First, MCP is a doorway, not a product.** A connection standard does not create willingness to pay. **Second, the money gathers in two places:** with those who answer for an outcome, and with those who own the data and the door in front of it. **Third, the main risk is not a lack of customers but margin.** When the owner of the door sets the toll and also runs its own agent, the seller of outcomes standing on that door gets squeezed. All three are interpretation.

```mermaid
flowchart LR
  U["Customer budget"] --> O["Outcome seller: paid per resolution"]
  U --> D["Door owner: paid per action"]
  O --> D
  O --> M["Model company: paid per token"]
  U --> S["Tool store: meters and shares"]
  S --> T["Tool developer"]
```

## What the five models show so far

| Model | Who pays, for what | Confirmed scale or terms | Catch |
|---|---|---|---|
| Outcome billing | Companies, per resolution | Sierra says $400M+ ARR; Fin from $0.99 per outcome | Vendor carries model cost and failures |
| Door toll | Companies, per agent action | Salesforce $0.01 or $0.10, not yet metered | Only system-of-record owners can do it |
| Usage store | Users, per run | Apify: over $2M paid in October, about 5,000 creators | 20% commission, platform usage deducted |
| Platform listing | Often no payment path | 10,000+ ChatGPT plugins; 2,000+ Claude connectors and plugins | Exposure is not revenue |
| Agent micropayments | Agents, per call | x402: about $1M in 30 days | Small; raw counts include wash and test activity |

Sources: [Sierra](https://sierra.ai/blog/our-customers-ambition-is-accelerating-our-growth), [Fin](https://fin.ai/pricing), [Salesforce](https://www.salesforce.com/news/stories/agents-pricing-packaging-update/), [Apify terms](https://docs.apify.com/legal/store-publishing-terms-and-conditions), [OpenAI](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/), [Claude](https://claude.com/blog/claude-marketplace), [IAM Insights](https://insights.bostonidentity.com/research/ai-engineer-worlds-fair-2026-10-18-ai-agents-still-won).

A figure widely repeated in this field is missing from the table: that under 5% of MCP servers earn a single dollar. The page that states it gives no sample, date or method, and its publisher sells a monetization toolkit ([SettleGrid](https://settlegrid.ai/learn/state-of-mcp-2026)). Much of the material on MCP income is written by companies selling MCP billing. Anyone planning a business should discount that first.

## App stores collected a toll. AI stores have not built the till

Apple's App Store was a payment system as much as a shelf. AI stores so far are mostly shelf. OpenAI says ChatGPT has 10,000+ plugins, yet its rules allow commerce "only for physical goods" and bar selling subscriptions, digital content, tokens or credits. Displaying subscription plans is also barred; what remains is letting users sign in to an account they already pay for ([OpenAI guidelines](https://developers.openai.com/plugins/plugin-guidelines)). OpenAI says it is working to support a wider range of commerce ([OpenAI docs](https://developers.openai.com/plugins/build/monetization)).

The Claude Marketplace shows the same line within one shop. Connectors and plugins number more than 2,000. Agents and products, which eligible companies can buy with their existing Anthropic commitment, number 48, and buying is in limited preview ([Claude Marketplace](https://claude.com/platform/marketplace)). Cursor and Harvey are on that shelf. The pages reviewed for this article did not state a commission or a way to sell connectors. The 48 are finished products aimed at companies. The 2,000 are doorways to services sold elsewhere. Money moves where there is a finished product and an approved corporate budget.

The protocol leaves this empty too. The official MCP extensions list has authorization, apps, tasks and more, but no payments ([MCP extensions](https://modelcontextprotocol.io/extensions)), and the November 16 roadmap does not list payments as a priority ([MCP roadmap](https://modelcontextprotocol.io/development/roadmap)). A standard that does not settle who gets paid leaves that to whoever owns the door.

## Agents can pay. They mostly do not

The payment rails exist. AWS documentation describes agents paying through x402 and the Stripe-and-Tempo protocol MPP ([AWS](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/payments.html)). Cloudflare announced a gateway in July to price pages, APIs and MCP tool calls; that post offered a waitlist ([Cloudflare](https://blog.cloudflare.com/monetization-gateway/)).

Volume is another matter. A report Visa commissioned from Artemis put x402's cumulative volume through April 21, with identified wash and test activity removed, at about $15 million across 109.6 million transactions ([Visa](https://www.visa.com/en-us/thought-leadership/innovation/agentic-payments-from-the-ground-up)). That is about 14 cents each. Curn's account is that sellers such as Apify, Exa and Perplexity earn far more than $1 million a month from agents, but through API keys. A person signs a contract and issues a key; the agent spends within it. The payer is still a company's purchasing process. The agent is a new kind of caller, not yet a new kind of customer.

OpenAI's retreat points the same way. In March it said the first version of Instant Checkout lacked flexibility and let merchants use their own checkout ([OpenAI](https://openai.com/index/powering-product-discovery-in-chatgpt/)). On December 2 it expanded the Dots agent with a wallet, but the user approves every purchase.

## Even the store that pays averages about $400

Apify is the best case for an independent tool developer. Creators receive 80% of fees minus platform usage costs ([Apify terms](https://docs.apify.com/legal/store-publishing-terms-and-conditions)). Dividing $2 million by its figure of about 5,000 creators gives roughly $400 a month. That is this article's arithmetic, not a median Apify published. Apify also says "many developers earn over $3k" ([Apify](https://apify.com/partners/actor-developers)). If both hold, earnings lean to the top and a large share of creators probably earn less than the average.

Why does Apify pay where other shelves do not? What it sells is not the connection but the run: servers, proxies and data collected today. Each call has a cost, so each call can have a price. A server that wraps someone else's API has no such cost of its own, and little reason for a customer to pay it separately. The way to test an MCP business is to take MCP away. If nothing remains to sell, there was no product. This is interpretation.

## Outcome sellers earn the most, on someone else's land

At the other end is outcome billing. Sierra says it passed $400 million in ARR in October ([Sierra](https://sierra.ai/blog/our-customers-ambition-is-accelerating-our-growth)), and that it charges "for outcomes, not usage or tokens" ([Sierra](https://sierra.ai/blog/series-f-30b)). Fin charges from $0.99 per outcome and at most once per conversation. Salesforce agreed in June to buy Fin, formerly Intercom, for about $3.6 billion ([Salesforce](https://www.salesforce.com/news/press-releases/2026/06/15/salesforce-signs-definitive-agreement-to-acquire-fin/)), and completed the deal in September. These are company figures; Sierra has not published its margin.

Outcome prices sell because they match how companies already buy: a resolved ticket replaces a known labor cost. The vendor takes on the model bill and the failures. Then comes the land. On December 2 Salesforce published prices for agents that act for a whole organization: $0.01 for a simple read or write on one object and $0.10 for work across objects or any call that triggers a Flow or Apex. A simple update that fires such automation counts at the higher price. Nothing is charged today, and metering needs at least 30 days' written notice ([Salesforce](https://www.salesforce.com/news/stories/agents-pricing-packaging-update/)).

The least noticed sentence is this one. Agentforce and Slackbot, and the acquired Fin and Qualified, "sit outside this meter," because they are "sold under their own published pricing."

Work through a ticket. Suppose an outside service agent also charges $0.99, makes five simple lookups and two updates that trigger automation. The toll is $0.25, a quarter of its price. Ten higher-priced actions cost $1.00, more than the outcome itself. Salesforce's text reads as if the customer pays, so this is not a direct bill to the vendor. But the customer compares totals: $1.24 for the outsider against $0.99 for Fin. These are this article's assumptions, and Salesforce does not say how a vendor's service agent will be classified or whether partners get a discount. It does say its own agents are not free.

## Korea has already ruled on this shape of problem

Korean law has a name for it. In June 2021 the Supreme Court defined margin squeeze as a vertically integrated dominant firm narrowing the gap between wholesale and retail prices so that downstream rivals cannot compete effectively. LG Uplus sold transmission to rival business-messaging firms at 10 to 20 won per message and sold its own service at a price in the 8-won range. The court overturned a ruling for LG Uplus and sent the case back, saying there was room to find the conduct unfair ([Supreme Court 2018Du37700](https://www.law.go.kr/LSW//precInfoP.do?precSeq=233947)). In January 2023 the Seoul High Court ruled for the regulator in the LG Uplus and KT cases ([Asia Economy](https://www.asiae.co.kr/en/article/2023011709350006062)).

Text transmission was then what a customer database is now: the upstream input. This article does not claim Salesforce has broken the law. It has not been found dominant in Korea, no meter is running, and the LG Uplus retail price was below its wholesale price, which is not shown here. The point is narrower. A toll that exempts the owner's own agent has the shape that case examined, and regulators should ask for the numbers before metering starts, not after rivals leave. This site wrote on November 25 that Google's Workspace mandate prices AI calls separately ([earlier article, in Korean](https://now.zeta4.net/a/2026-11-25-google-workspace-mcp-mandate-agent-toll)). Salesforce adds the next step: pricing the caller while sparing its own.

Korea is also building a store with public money. A Kakao consortium is building an AI agent marketplace for the Ministry of Science and ICT, at about 11 billion won including private funds, with a first service then planned within the year and functions through to settlement ([Asia Today](https://www.asiatoday.co.kr/kn/view.php?key=20260806010001956)). No coverage reviewed here gives fees or revenue shares. Kakao's PlayMCP had 468 public servers and about 109,000 calls a day in September ([ETNews](https://www.etnews.com/20260917000296)); no developer income was reported. A publicly funded store should publish money paid to developers, not tools registered. This article expected the first release to announce the second and not the first.

On December 4, the Ministry of Science and ICT and the National Information Society Agency announced the launch of the marketplace built by the Kakao consortium ([ministry announcement](https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792362)). Be My Agent’s provider terms, effective that day, provide in Article 25 that posted call prices do not count as settlement revenue before paid services launch, and providers cannot sell products for payment through the service during that period. Deployment costs are deducted from provider credits. Commissions and settlement schedules are to be specified before paid service begins ([provider terms](https://www.be-myagent.ai/policy/provider-terms)).

The opening is confirmed, but an operational revenue mechanism is not. Provider responsibilities and resource costs have been defined; the current terms do not establish developer sales revenue. Paid-service rules and actual payouts remain separate checks.

## If you are building one now

- **Do not sell the MCP server. Sell what is behind it.** Data you collect, computation you run or a service already paid for. Use MCP to make existing customers stay, which is also what ChatGPT's rules permit.
- **For a small tool, choose a place that meters.** A store that bills and deducts cost per run beats a bigger store with no payment path. Treat listing counts and store traffic as marketing, not revenue.
- **If you sell outcomes, put the toll in the contract.** Let prices adjust when a system of record starts charging, and count actions per resolved case now.
- **Keep one system of record of your own.** Approval logs, outcome records, domain data. Whoever owns nothing but the conversation pays everyone.
- **Do not put x402 in the revenue plan yet.** Supporting it costs little; expecting income from it is unsupported by the volume so far.

## What could not be confirmed

- No audited figure for independent MCP developer income was found. Apify's and Sierra's numbers are their own.
- The x402 $1 million comes from a third-party summary of Curn's talk; the exact 30-day window and the slides were not available.
- The Claude pages reviewed state no commission. A zero-commission claim appears only in commentary and is not used.
- Salesforce's prices are announced, subject to change and not in force. Its third-quarter release on December 2 gave no Agentforce ARR figure, so the scale of its own agent revenue this quarter is unknown ([Salesforce](https://www.salesforce.com/news/press-releases/2026/12/02/fy27-q3-earnings/)).
- The Cloudflare status is as of its July post.
- The three judgments, the ticket arithmetic, the competition-law comparison and the advice are this article's own.

## Update Log

- 2026-12-31: Dec 4 Be My Agent opens; provider terms Art. 25 bar paid sales and settlement until paid service launch

## Sources

- [AI agent marketplace launch — Ministry of Science and ICT (2026-12-04)](https://www.korea.kr/briefing/pressReleaseView.do?newsId=156792362)
- [AI agent marketplace opening and travel agent launch — Ministry of Foreign Affairs policy summary (2026-12-04)](https://www.mofa.go.kr/www/brd/m_29689/view.do?page=1&seq=395)
- [Be My Agent Provider Terms, Article 25 (effective 2026-12-04)](https://www.be-myagent.ai/policy/provider-terms)
- [Run by Apify 2026 keynote — Apify (2026-12-03)](https://blog.apify.com/run-by-apify-2026-keynote/)
- [Apify Store Publishing Terms and Conditions (2026-09-15)](https://docs.apify.com/legal/store-publishing-terms-and-conditions)
- [Actor developers — Apify](https://apify.com/partners/actor-developers)
- [x402 saw about $1 million in agent payments in 30 days — IAM Insights (2026-11-15)](https://insights.bostonidentity.com/research/ai-engineer-worlds-fair-2026-10-18-ai-agents-still-won)
- [Agentic payments from the ground up — Visa (2026-07-14)](https://www.visa.com/en-us/thought-leadership/innovation/agentic-payments-from-the-ground-up)
- [AgentCore payments — AWS documentation](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/payments.html)
- [Monetization Gateway — Cloudflare (2026-07-01)](https://blog.cloudflare.com/monetization-gateway/)
- [Plugin guidelines — OpenAI](https://developers.openai.com/plugins/plugin-guidelines)
- [Plugin monetization — OpenAI](https://developers.openai.com/plugins/build/monetization)
- [Bringing dots to more people in ChatGPT — OpenAI (2026-12-02)](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/)
- [Powering product discovery in ChatGPT — OpenAI (2026-03-24)](https://openai.com/index/powering-product-discovery-in-chatgpt/)
- [Claude Marketplace — Claude (2026-09-23)](https://claude.com/blog/claude-marketplace)
- [Claude Marketplace agents and products — Claude](https://claude.com/platform/marketplace)
- [MCP extensions](https://modelcontextprotocol.io/extensions)
- [MCP roadmap (2026-11-16)](https://modelcontextprotocol.io/development/roadmap)
- [Agent pricing and packaging update — Salesforce (2026-12-02)](https://www.salesforce.com/news/stories/agents-pricing-packaging-update/)
- [Third quarter fiscal 2027 results — Salesforce (2026-12-02)](https://www.salesforce.com/news/press-releases/2026/12/02/fy27-q3-earnings/)
- [Agreement to acquire Fin — Salesforce (2026-06-15)](https://www.salesforce.com/news/press-releases/2026/06/15/salesforce-signs-definitive-agreement-to-acquire-fin/)
- [Salesforce completes acquisition of Fin (2026-09-10)](https://www.salesforce.com/news/press-releases/2026/09/10/salesforce-completes-acquisition-of-fin/)
- [Fin pricing](https://fin.ai/pricing)
- [Our customers' ambition is accelerating our growth — Sierra (2026-10-30)](https://sierra.ai/blog/our-customers-ambition-is-accelerating-our-growth)
- [Series F — Sierra (2026-11-23)](https://sierra.ai/blog/series-f-30b)
- [State of MCP Monetization 2026 — SettleGrid (2026-03)](https://settlegrid.ai/learn/state-of-mcp-2026)
- [Supreme Court of Korea 2018Du37700 (2021-06-30)](https://www.law.go.kr/LSW//precInfoP.do?precSeq=233947)
- [LG Uplus and KT lose suit over FTC fine — Asia Economy (2023-01-17)](https://www.asiae.co.kr/en/article/2023011709350006062)
- [Kakao to build government AI agent marketplace — Asia Today (2026-08-06)](https://www.asiatoday.co.kr/kn/view.php?key=20260806010001956)
- [PlayMCP servers grow 31-fold — ETNews (2026-09-17)](https://www.etnews.com/20260917000296)

---

This article was drafted with AI from public sources and reviewed by the editor before publication. Please verify the linked primary sources before making important decisions.
