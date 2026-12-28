---
title: Anthropic Removes Hidden Claude PC Scanner, Yet Trust Questions Remain
slug: 2026-12-29-anthropic-claude-desktop-umber-finch-device-check
topic: ai
lang: en
published_at: 2026-12-29T02:01:40+09:00
summary: Anthropic stripped its hidden "Umber Finch" device-inspection module from Claude Desktop on December 28 after developers reverse-engineered the encrypted scanner. The company said the test targeted account farms and resellers without reading chats. The core problem is not chat snooping, but deploying an undisclosed, remotely triggered PC scanner with no opt-out for the second time in six months.
tags:
  - GlobalAIBriefing
  - Anthropic
  - ClaudeDesktop
  - Privacy
  - DeviceAttestation
  - AISecurity
  - DeveloperTools
tracking:
  status: ongoing
  checkpoints:
    - date: 2027-01-31
      note: Check whether Anthropic discloses Umber Finch test scope, data retention, and formal client device-check policy
    - date: 2027-03-31
      note: Verify whether Claude Desktop, CLI, and Android updates introduce replacement device checks or user opt-out controls
generated_by: gemini
model: gemini-4-neon-high
---

# Anthropic Removes Hidden Claude PC Scanner, Yet Trust Questions Remain

## Verdict: Not Reading Chats Does Not Clear the Line

Anthropic stripped a hidden PC inspection module called "Umber Finch" from its Claude Desktop app on December 28 after outside developers exposed the encrypted binary. Independent researchers behind the LiteLoaderCC project unpacked the installer and published a technical teardown, prompting Anthropic's Addy Osmani to confirm on X on December 27 that the code was a limited anti-abuse test aimed at catching account farms and unauthorized resellers—and that it did not read user chats ([The Next Web](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic), [X / Addy Osmani](https://x.com/addyosmani/status/2137276318526148657)). By December 28, Anthropic shipped updated installers (`20.3155.2` and `19.39161.8`) that removed the binary and its calling code altogether ([LiteLoaderCC](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md), [Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/anthropic-disables-hidden-claude-desktop-device-inspection-test-following-spyware-accusations-umber-finch-component-could-tally-keypresses-check-open-ports-and-scan-hardware-to-detect-misuse)).

Both viral panic calling Claude "chat-reading spyware" and easy relief that the file is gone miss the deeper problem. Even taking Anthropic's explanation at face value, shipping an encrypted, server-triggered module with no user notice and no opt-out switch to inspect antivirus software, open network ports, and input counts crosses the boundary between fraud prevention and unconsented endpoint surveillance. More troublingly, this is the second time in six months Anthropic has pulled undisclosed client-side enforcement code after reverse engineers caught it. Deleting one binary does not rebuild trust. That is our editorial assessment.

## Inside the Encrypted Scanner: Capability vs. Live Capture

According to LiteLoaderCC's December 25–28 technical audit, the encrypted payload (`umber-finch.bin`) appeared in a Linux release on December 15 and in the December 24 Windows and macOS stable release (`20.3155.1`, roughly 255 KB) ([LiteLoaderCC](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md), [The Next Web](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)). The file sat dormant on disk until about 30 seconds after sign-in, when the desktop client contacted Anthropic's `device_check_token` endpoint to receive a one-time AES-256-GCM decryption key and a list of requested checks. Using that key, the app decrypted an internal 61 KB WebAssembly module to inspect the machine ([LiteLoaderCC](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md)).

Careful reporting requires separating what the code could ask from what it actually sent. When LiteLoaderCC executed the decrypted module offline on a Windows test machine, it ran 153 native system queries and assembled a 136-field report ([LiteLoaderCC](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md), [BleepingComputer](https://www.bleepingcomputer.com/news/security/anthropic-removes-claude-app-system-scanner-after-backlash/)). Those checks spanned Windows machine IDs, TPM security chip keys, Secure Boot and BitLocker status, antivirus configuration, loaded hooking or sandbox libraries such as Frida and Sandboxie, open TCP listening ports including proxy port 7890, hosts-file edits, and usernames. It also tallied keyboard and mouse events over a five-second window—counting activity without recording typed letters or cursor coordinates ([LiteLoaderCC](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md)).

In the single live session LiteLoaderCC captured, however, Anthropic's server requested 26 checks rather than all 153, and researchers found no query for chat text ([LiteLoaderCC](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md), [The Next Web](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)). Even so, the outrage was predictable. The app offered no user toggle to disable the scan, and Anthropic's privacy policy mentions collecting device type, OS, and identifiers to fight fraud without disclosing antivirus checks, listening-port scans, or keyboard event tallies ([Anthropic Privacy Policy](https://www.anthropic.com/legal/privacy), [The Next Web](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)).

![Chart comparing Claude Umber Finch inspection scope and remaining client telemetry: 153 offline queries and 136 max fields versus 26 server-requested checks in a live session and 0 traces in December 28 build 20.3155.2, alongside remaining telemetry paths across Claude Desktop, Claude Code CLI, and Android](./2026-12-29-anthropic-claude-desktop-umber-finch-device-check/claude-device-check-scope-20261229-en.webp)

*Photo: Zeta4 Now Editorial (based on LiteLoaderCC, The Next Web, and Tom's Hardware primary sources) · Source: https://now.zeta4.net · License: Zeta4 Now Original (CC BY 4.0)*

## A Six-Month Pattern of Undisclosed Enforcement Tests

What turns this into a governance problem rather than a one-off misstep is its July 2026 precedent. Six months ago, reverse engineers discovered obfuscated code inside Anthropic's Claude Code CLI that checked for mainland China timezones and local corporate proxy domains ([South China Morning Post](https://www.scmp.com/tech/big-tech/article/3359375/alibaba-bans-staff-using-claude-code-over-anthropic-spyware-concerns), [The Next Web](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)). Anthropic likewise described that code as an experiment against unauthorized resellers and model distillation, yet Alibaba banned employees from using Claude Code over security concerns before Anthropic removed it ([South China Morning Post](https://www.scmp.com/tech/big-tech/article/3359375/alibaba-bans-staff-using-claude-code-over-anthropic-spyware-concerns)).

The timing also overlapped with an enforcement wave in mid-December. On December 16, Anthropic's Lydia Hallie acknowledged that tightened anti-abuse bans targeting account farms and resellers had accidentally swept up legitimate paying users ([The Next Web](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)). After Osmani's December 27 explanation drew more than 4.3 million views, X users attached a Community Note stating that collecting device data without consent fits a common definition of spyware, while cryptographer Nadim Kobeissi urged users to uninstall Claude ([The Next Web](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)). Osmani distanced himself in follow-up replies, saying he was not involved in shipping the changes and pushed to turn them off as soon as he learned about them ([The Next Web](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)).

## Client Telemetry Across Claude's Three Platforms

| Platform | Key Device and Environment Data Observed | User Controls Available | Open Issues After December 28 Removal |
| :--- | :--- | :--- | :--- |
| Claude Desktop (Win / Mac) | Former Umber Finch checks (machine ID, TPM, antivirus, open ports, 5-sec input counts) plus 4 other paths: usage stats, web performance, anonymous failure logs, and Sentry crash dumps | Statistics cookie stops usage events; no personal switch for anonymous failures, crash dumps, or device checks | Umber Finch removed in `20.3155.2`; older `20.3155.1` builds retain it, and any server-side replacement remains unknown |
| Claude Code (CLI) | No Umber Finch, but model requests carry `device_id`, working directory, and Git status; captured startup batch sent 102 events (`tengu_init` with 68 fields) | Env vars (`DISABLE_TELEMETRY`, etc.) stop event logging; model-request identity and path cannot be disabled | Pointing `ANTHROPIC_BASE_URL` at a custom corporate gateway does not stop first-party telemetry to `api.anthropic.com` |
| Claude Android App | Sift SDK transmits raw Android ID before sign-in; APK also contains an encrypted VM (`device_check_token`) plus Play Integrity attestation | Limited org analytics and location toggles; no personal switch for Sift or device-check VM | Only the Desktop binary was removed; Android's encrypted device-check architecture remains in place |

Source: [LiteLoaderCC Technical Audit (2026-12-28)](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md), [The Next Web (2026-12-28)](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic).

```mermaid
flowchart LR
    A["Flat-Rate Subscriptions vs API Costs"] --> B["Account Farms and Gray Resellers"]
    B --> C["Undisclosed Client Device Scanners"]
    C --> D["Reverse-Engineering Backlash"]
    D --> E["Emergency Removal Without Policy Reform"]
    E --> F["Need for Clear Notice and Enterprise Opt-Outs"]
```

As this cycle illustrates, removing Umber Finch does not resolve the economic conflict driving it. Flat-rate subscriptions subsidizing heavy coding and agent workloads create massive arbitrage for account farms and proxy resellers. AI labs have a legitimate interest in fighting abuse, but running undisclosed system scanners on developer workstations—where proprietary repositories, local services, and credentials live—undermines the enterprise trust Anthropic relies on. Unless Anthropic publishes explicit client-attestation rules, retention limits, and verifiable opt-out controls across Desktop, CLI, and mobile, the same clash will return. That is an editorial judgment.

## Three Immediate Checks for Korean Enterprises and Developers

Many South Korean tech companies, startups, and engineering teams already run Claude Desktop and Claude Code on corporate laptops. Security teams should act on three concrete items right away.

- **Patch Claude Desktop past `20.3155.1` immediately**: Installs from December 24 or earlier still carry the encrypted binary. IT administrators should push `20.3155.2` or newer across endpoints and ask Anthropic in writing whether Team and Enterprise plans are exempted from experimental client-side checks.
- **Explicitly disable CLI telemetry even behind a corporate proxy**: LiteLoaderCC showed that redirecting `ANTHROPIC_BASE_URL` to an internal gateway does not halt event batches to `api.anthropic.com`. Organizations guarding internal repo metadata should enforce `DISABLE_TELEMETRY=1` and `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1` in standard developer configs.
- **Audit installed AI apps as endpoint software, not web chatbots**: Under South Korea's Personal Information Protection Act (PIPA), collecting persistent device identifiers and behavioral telemetry requires clear notice and consent. CISOs and regulators should review whether desktop AI agents inspect security tools, open ports, or crash memory dumps before approving workplace deployment. That is our interpretation.

## Also Worth Watching

- **China's top three state banks plan 10–15% cybersecurity budget hikes for 2027 (Dec 28)**: Reuters reported that ICBC, Agricultural Bank of China, and China Construction Bank plan to boost 2027 cybersecurity spending by 10% to 15% to counter AI-assisted hacking and begin post-quantum encryption trials ([The Next Web / Reuters](https://thenextweb.com/news/china-banks-cybersecurity-ai-hackers-payment-firms)). The move follows Christmas Eve attacks that hit over 50 Chinese payment firms via corporate accounting software links ([Zeta4 Now Dec 28 report](https://now.zeta4.net/en/a/2026-12-28-ai-bank-attacks-china-payments-deepmind-crypto-guardrails)), with security firm 360 reporting that roughly 67% of tasks on an ARTEX-based attack platform aimed to steal funds.
- **AI medical scribes spark surprise-bill debate across U.S. clinics (Dec 26–28)**: Reporting by *The Washington Post* and KFF Health News documented U.S. patients hit with unexpected bills—including over $700 in Massachusetts and $324 in New York—after ambient AI note-takers logged casual remarks during legally free annual checkups ([The Washington Post](https://www.washingtonpost.com/health/2026/12/26/how-doctors-ai-note-takers-can-generate-surprise-bills-patients/), [The Next Web](https://thenextweb.com/news/ai-scribes-surprise-medical-bills-patients-us)). A UCSF Health study of 1.2 million visits also linked AI scribe use to roughly $3,044 more in annual Medicare-rate billing per physician, fueling debate over better documentation versus inflated coding.

## What Remains Unverified

- Anthropic has not disclosed how many accounts were included in the Umber Finch test, which exact fields were transmitted or retained on its servers, or whether Umber Finch signals directly triggered the mid-December ban wave.
- While byte-level verification confirmed that `20.3155.2` removed `umber-finch.bin` and its calling code, it remains unverified whether Anthropic replaced it with another server-side check or altered Desktop's four other telemetry paths.
- Full texts of paywalled or access-restricted reports from *BleepingComputer*, *The Washington Post*, and *Reuters* could not be fetched directly; core figures and quotes were cross-checked against LiteLoaderCC's public GitHub audit and full reports from *The Next Web* and *Tom's Hardware*.
- Framing the Umber Finch controversy around undisclosed endpoint inspection and a six-month repeat pattern—as well as the three recommendations for Korean enterprises and developers—represents editorial analysis grounded in verified facts.

## Sources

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

This article was drafted with AI from public sources and reviewed by the editor before publication. Please verify the linked primary sources before making important decisions.
