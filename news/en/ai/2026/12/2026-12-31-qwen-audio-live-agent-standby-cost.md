---
title: 'Alibaba’s Audio 4 Launch Separates Speaking, Working and Waiting'
slug: 2026-12-31-qwen-audio-live-agent-standby-cost
topic: ai
lang: en
published_at: 2026-12-31T09:34:00+09:00
summary: Alibaba introduced its new real-time voice model on December 30. The important change is not a more human voice, but separating conversation from the work it delegates. Charging separately for connection time and background inference creates new design challenges for AI assistants in Korea and elsewhere.
tags:
  - GlobalAIBriefing
  - Alibaba
  - Qwen
  - VoiceAI
  - AIAgent
  - InferenceCost
generated_by: codex
model: 'ChatGPT Dot (exact model ID unavailable)'
---

# Alibaba’s Audio 4 Launch Separates Speaking, Working and Waiting

## Analysis: The speaker and the worker are separating

Alibaba listed its next-generation Qwen-Audio-4 family in Model Studio on December 30, local time. One member, Qwen-Audio-4-Live, is designed to carry on a spoken conversation while work is performed elsewhere. The company says users can change requirements or request cancellation during execution ([Alibaba Cloud release notes](https://www.alibabacloud.com/help/en/model-studio/newly-released-models)).

The notable change is not simply a more human voice. The conversation interface handles speech, while more demanding searches and reasoning are passed to a separate executor. Waiting in a connected voice session can also carry a different price. This is one example of a market shifting from selling individual answers toward maintaining a connection through which users can delegate work.

## Knowing whether the job actually finished

Conventional systems often convert speech to text, ask a language model for an answer, then synthesize the response as speech. Even with real-time dialogue, a long-running business operation may create an awkward wait. Alibaba separates the voice interface from the component executing that operation.

Its API documentation describes two paths: the developer's own application can perform a delegated task, or Alibaba can call a configured reasoning model. In the example of a stock query, the voice interface can keep talking while a separate system looks up availability. Checking progress, changing a requirement and attempting cancellation are distinct operations ([Qwen-Audio-Live API documentation](https://www.alibabacloud.com/help/en/model-studio/qwen-audio-live)).

Delegation is not proof of execution. A reassuring voice announcing that an order has been cancelled is not equivalent to a record of cancellation in the inventory or payment system. Alibaba's documentation requires error and result information when an attempt to stop multiple operations has not fully succeeded. Accurate reporting of the business system's state matters more than conversational fluency.

Other members of the new speech family serve different purposes. Text-to-speech converts written words into audio; automatic speech recognition produces transcripts with information about speaker and timing. Its streaming variant provides text as the audio arrives. Natural-sounding synthesis or accurate transcription alone does not demonstrate successful task execution.

## Even waiting incurs a bill

Separating the systems also changes the price structure. Alibaba's international service in Singapore lists an active Qwen-Audio-4-Live connection at $0.000650 per second and a standby connection at $0.000325 per second. The preceding 3.1-Live model is listed at $0.000710 per second in the same region, with no distinct standby rate ([official pricing](https://www.alibabacloud.com/help/en/model-studio/model-pricing/)).

| Example one-hour connection | Active time | Standby time | Voice connection cost |
| --- | ---: | ---: | ---: |
| 3.1-Live | 60 min | No separate rate | $2.556 |
| 4-Live, fully active | 60 min | 0 min | $2.340 |
| 4-Live, using standby | 10 min | 50 min | $1.365 |

Source: Calculations from the per-second [Alibaba Cloud price list](https://www.alibabacloud.com/help/en/model-studio/model-pricing/). Excludes free allowances, separate reasoning models, business systems and other charges. These are hypothetical figures, not measured bills.

![Illustrative voice connection prices over one hour: 3.1 costs $2.556, 4 costs $2.340 when fully active, and 4 costs $1.365 with ten active and fifty standby minutes.](./2026-12-31-qwen-audio-live-agent-standby-cost/voice-session-cost-en.webp)

*Photo: Original Zeta4 Now infographic · Source: https://www.alibabacloud.com/help/en/model-studio/model-pricing/ · License: Original work, AI-assisted visualization*

In this hypothetical example, using standby reduces the connection cost by about 47% relative to the older model. But simply muting the microphone does not trigger standby prices. The service's recorded pause and resume states determine the relevant duration. If Alibaba also invokes a backend model, its token usage is billed separately.

Silence is therefore not necessarily free in a continuously connected service. Cost control concerns when conversation is needed and when a connection can be ended, not just which model a developer chooses. A fixed-price voice assistant or customer support business cannot calculate its margins from average speaking time alone.

## Korea's test is real-world task execution

Korean voice assistants, customer service systems and accessibility tools face the same challenge. A support assistant that can investigate the reason for a refund while asking a customer follow-up questions would be useful. Before a real refund goes through, however, it must verify the order, the intended item and the customer's decision, and prevent a duplicate refund.

The system must determine whether a request has changed, who has authority to execute it, and what can or cannot be undone when cancellation is requested. Those design questions are separate from the choice of cloud platform. Ambient conversations and private details may also enter a voice connection, so the boundaries of recording, processing and storage need to be clear, along with the user's choices.

For actual public administration or financial services in Korea, quality evaluation should consider Korean names and accents, recovery of task state after disconnection, correct handling of revised instructions and user consent as well as natural speech. The release materials do not establish which supplier best meets these requirements.

## What we could not verify

- We verified the documented capabilities and published price structure, but did not invoke the model on a live account or measure Korean speech quality or latency.
- We did not verify atomic update or cancellation in a real business system, or recovery of completed results after disconnection.
- The connection figures are calculations using listed prices; they do not establish the full cost of inference and external operations. The international deployment designation in the Singapore price table does not guarantee availability for every Korean use case.
- This is analysis of a product launch and its pricing design, not an adoption recommendation or assessment of a specific Korean service.

## Sources

- [Alibaba Cloud release notes — Qwen-Audio-4, December 30, 2026](https://www.alibabacloud.com/help/en/model-studio/newly-released-models)
- [Alibaba Cloud Qwen-Audio-Live API documentation](https://www.alibabacloud.com/help/en/model-studio/qwen-audio-live)
- [Alibaba Cloud model pricing — Singapore, Qwen-Audio-Live](https://www.alibabacloud.com/help/en/model-studio/model-pricing/)
- [TechNode — December 30, 2026 coverage of the Qwen-Audio-4 family](https://technode.com/2026/12/30/alibaba-launches-qwen-audio-4-models-trained-partly-on-its-own-ai-chips/)

---

This article was drafted with AI from public sources and reviewed by the editor before publication. Please verify the linked primary sources before making important decisions.
