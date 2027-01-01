---
title: "How Pantry 0.6.2 and Base v1.11.0 separate project access from recording permissions"
slug: 2026-12-22-zeta4g-pantry-codex-agent-memory
topic: zeta4
lang: en
published_at: 2026-12-22T09:15:00+09:00
updated_at: 2027-01-01T15:11:29+09:00
summary: "Codex, Claude Code and Antigravity CLI can use the same personal project. Pantry summary autosave and the optional work uploads in Base v1.11.0 have separate controls."
tags:
  - Zeta4G
  - Pantry
  - Codex
  - Claude-Code
  - Antigravity-CLI
  - AI-agents
  - MCP
  - agent-memory
  - developer-workflow
generated_by: codex
model: gpt-6
series:
  slug: zeta4g-base-launch
  part: 4
  label: "Part 4 · Agent Memory & Pantry"
  in_feed: false
---

# How Pantry 0.6.2 and Base v1.11.0 separate project access from recording permissions

## Opening one project on two devices

A developer moving from a laptop to a server needs to know which project contains the earlier fix and how it was tested. [Zeta4G Pantry 0.6.2](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/v0.6.2) carries verified decisions and test results across Codex, Claude Code and Antigravity CLI (`agy`). Clients belonging to the same owner can use a personal project while keeping separate logins and sessions.

A general MCP client can already use graph and search tools. Pantry manages local development checkpoints and checks personal memory under the applicable connection policy. It needs a separately configured database and OAuth service.

![Editorial illustration of a luminous glass shelving pantry of structured knowledge cards bridged by glowing graph lines between two minimalist developer workstations](./2026-12-22-zeta4g-pantry-codex-agent-memory/pantry-handoff-hero.webp)

*Photo: Zeta4 Now (AI-generated image) · Source: https://now.zeta4.net · License: Zeta4 Now Original*

The official Zeta4Lab YouTube Short below introduces the exact workflow problem Pantry addresses—keeping yesterday's coding-agent decisions in a local Zeta4G graph database rather than re-explaining them in every new session (a [Korean intro Short](https://www.youtube.com/shorts/eHxZfTOZGOA) is also available).

[Still re-explaining yesterday's decisions? | Zeta4G #Shorts — Official Zeta4Lab YouTube](https://www.youtube.com/shorts/DUCXGlKG7cA)

## Why a project link and a saved record need separate checks

1. The owner approves a personal folder and a GitHub owner. A rule such as `~/github/example example` applies under each device's home. Exclude local-only folders with rules such as `!~/github/example/private`.
2. On a development request, the client checks the local policy and repository. Since Base 1.9.0, an approved repository can reuse a link or create an empty project. Manual links take priority. An empty project contains no conversation.
3. The client checks the actual personal project and grant with `memory_projects`. When resuming, it compares the original memory with the current code. After saving, it reads the result with `memory_get` to verify the link to the original session.

```mermaid
flowchart LR
  Start["1. Start\nVerify checkout & resume"] --> Opt["2. Clarify Once\nBuilt-in prompt optimization"]
  Opt --> Work["3. Develop\nImplement, test, review"]
  Work <--> Ckpt["4. Local Checkpoint\nRecover after interruption"]
  Work --> End["6. Finish\nVerify tests & hand off"]
  Mem["5. Your Zeta4G MCP\nmy-zeta4g (optional)"] -->|"Scoped recall"| Start
  End -->|"Approved save & memory_get readback"| Mem
```

## Controls for summaries, secrets and work records

**Summary autosave.** Pantry 0.6.2 defaults to autosave in registered personal write checkouts. It saves at most one verified, de-identified summary per task. Each checkout can opt out. On compatible servers Codex and Claude Code also check account preferences and project exclusions. Shared-only, read-only and local-only checkouts never autosave.

**Secret values.** Since Base 1.10.0 an operator can grant `secrets` separately on the owner's personal CLI connection. Although `z4g memory secret` masks matching command output, Base stores the value as plaintext. Protect backups and exports accordingly.

**Work records.** In [Base v1.11.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.11.0), `z4g memory work` accepts a session, a turn, batches of steps and corrections. The operator must list the agent in `records` on the personal CLI connection. These records can include original prompts and tool output. Summary filters do not apply, so review the payload first. An upgrade by itself does not start recording.

Batches can arrive out of order. A sender may retry the same request but cannot change a previously accepted final step number. While any earlier steps are missing, the server asks the sender to retry a review later.

## Checking installation and access

Follow the [client installation guide](https://github.com/zeta4lab/zeta4g-plugins/wiki/Install-and-Update). Codex and Claude Code use their respective marketplaces. Antigravity CLI installs a package folder. Keep one active installation per client. In Codex, open `/hooks` and review the 10 commands for 9 events. The two `PreToolUse` hooks check MCP calls and Bash commands separately. Approve the hooks you trust and reopen Codex. The Bash check for accidental access to the `z4g` login file runs only after approval. A command can still run if the hook fails.

With a trusted 0.6.2 checkout, Git, Python 3.11 or later and the target CLI, run the applicable test below. Each uses a disposable profile.

```bash
python3 -B -m tests.codex.install
python3 -B -m tests.claude.install
python3 -B -m tests.agy.install
```

After the installation test, verify the actual login and project grant in each client. Use `doctor` for the installation and `status` for sessions and unverified saves. Version 0.6.2 can deny a delayed memory check before transmission. If delivery is uncertain, reconcile the original request before starting another save.

## Notes on Data

- Pantry is governed by [Zeta4G Workflow License 1.0](https://github.com/zeta4lab/zeta4g-plugins/blob/main/LICENSE), permitting personal and internal use on user-controlled infrastructure while requiring separate written permission for third-party SaaS, hosting, managed, or cloud services even when free (earlier Apache-2.0 grants remain intact; the server is licensed separately).

## Update Log

- 2026-12-22: Added the official English and Korean Zeta4G YouTube Shorts intro videos from `@zeta4lab`.
- 2026-12-26: Updated comprehensively for `Zeta4G Pantry 0.3.0-beta.12` (Codex CLI and Claude Code)—distinguishing general MCP clients from Pantry hosts, documenting Codex's 9 hooks vs. Claude Code's 8 hooks, built-in prompt optimization, account-wide folder/owner/repository approval, optional personal autosave and deduplication, current install/test commands, and official Pantry and Base wiki links.
- 2027-01-01 · Updated the three Pantry 0.6.2 clients and explained project access, summary saves and work uploads in Base v1.11.0.

## Sources

- [Zeta4G Base v1.11.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.11.0)
- [Zeta4G Pantry v0.6.2](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/v0.6.2)
- [Zeta4G Base v1.10.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.10.0)
- [Pantry 0.6.2 README](https://github.com/zeta4lab/zeta4g-plugins/blob/v0.6.2/README.md)
- [Base OAuth · MCP](https://github.com/zeta4lab/homebrew-tap/wiki/Remote-Personal-OAuth-and-Memory-MCP)
- [Zeta4G Pantry Plugins Wiki](https://github.com/zeta4lab/zeta4g-plugins/wiki)
- [Install and Update — Pantry Wiki](https://github.com/zeta4lab/zeta4g-plugins/wiki/Install-and-Update)
- [Setup, Account Approval, and Repository Binding — Pantry Wiki](https://github.com/zeta4lab/zeta4g-plugins/wiki/Setup-Account-Approval-and-Repository-Binding)
- [Personal Autosave and Deduplication — Pantry Wiki](https://github.com/zeta4lab/zeta4g-plugins/wiki/Personal-Autosave-and-Deduplication)
- [Handoff, Checkpoints, and Prompt Optimization — Pantry Wiki](https://github.com/zeta4lab/zeta4g-plugins/wiki/Handoff-Checkpoints-and-Prompt-Optimization)
- [Multi-Device Operations and Troubleshooting — Pantry Wiki](https://github.com/zeta4lab/zeta4g-plugins/wiki/Multi-Device-Operations-and-Troubleshooting)
- [Zeta4G Homebrew Tap Wiki](https://github.com/zeta4lab/homebrew-tap/wiki)
- [Zeta4G Pantry v0.3.0-beta.12 (Codex Release)](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/v0.3.0-beta.12)
- [Zeta4G Pantry zeta4g-pantry--v0.3.0-beta.12 (Claude Code Release)](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/zeta4g-pantry--v0.3.0-beta.12)
- [zeta4lab/zeta4g-plugins — GitHub Repository and README](https://github.com/zeta4lab/zeta4g-plugins/blob/main/README.md)
- [Pantry Account Repositories Guide (`docs/account-repositories.md`)](https://github.com/zeta4lab/zeta4g-plugins/blob/main/docs/account-repositories.md)
- [Pantry Personal Autosave Guide (`docs/personal-autosave.md`)](https://github.com/zeta4lab/zeta4g-plugins/blob/main/docs/personal-autosave.md)
- [Goal Contract Specification (`plugins/codex/zeta4g-pantry/skills/handoff/GOAL-CONTRACT.md`)](https://github.com/zeta4lab/zeta4g-plugins/blob/main/plugins/codex/zeta4g-pantry/skills/handoff/GOAL-CONTRACT.md)
- [Pantry Security, Privacy, and License (`SECURITY.md` · `PRIVACY.md` · `LICENSE`)](https://github.com/zeta4lab/zeta4g-plugins/blob/main/SECURITY.md)
- [Still re-explaining yesterday's decisions? | Zeta4G #Shorts — Official Zeta4Lab YouTube](https://www.youtube.com/shorts/DUCXGlKG7cA)
- [어제 정한 걸 오늘 또 설명하나요? | Zeta4G #Shorts — Official Zeta4Lab YouTube](https://www.youtube.com/shorts/eHxZfTOZGOA)

---

This article was drafted with AI from public sources and reviewed by the editor before publication. Please verify the linked primary sources before making important decisions.
