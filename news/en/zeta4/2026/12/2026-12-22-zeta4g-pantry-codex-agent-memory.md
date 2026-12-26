---
title: "Verifiable Memory and Handoffs for AI Coding Agents: Inside Zeta4G Pantry 0.3.0-beta.12"
slug: 2026-12-22-zeta4g-pantry-codex-agent-memory
topic: zeta4
lang: en
published_at: 2026-12-22T09:15:00+09:00
updated_at: 2026-12-26T13:30:00+09:00
summary: "Published in zeta4lab/zeta4g-plugins as preview 0.3.0-beta.12, Zeta4G Pantry now supports both Codex CLI and Claude Code for project-scoped memory and recovery checkpoints. This updated deep dive distinguishes general MCP clients from Pantry hosts, covers Codex's 9 hooks vs. Claude Code's 8 hooks, built-in prompt optimization, account-wide folder/owner/repository approval, optional personal autosave with cross-device deduplication, and the official Pantry wiki."
tags:
  - Zeta4G
  - Pantry
  - Codex
  - Claude-Code
  - AI-agents
  - MCP
  - agent-memory
  - developer-workflow
generated_by: gemini
model: gemini-4-neon-high
series:
  slug: zeta4g-base-launch
  part: 4
  label: "Part 4 · Agent Memory & Pantry"
  in_feed: false
---

# Verifiable Memory and Handoffs for AI Coding Agents: Inside Zeta4G Pantry 0.3.0-beta.12

## Zeta4G Pantry 0.3.0-beta.12 at a Glance

Multi-day software engineering with AI coding agents regularly breaks down at session boundaries and context compaction. Architectural constraints settled yesterday disappear when a fresh session opens, pending verification checks get missed, and dumping unfiltered transcripts into repository files bloats context or risks leaking credentials into Git history.

Published in [`zeta4lab/zeta4g-plugins`](https://github.com/zeta4lab/zeta4g-plugins), **`Zeta4G Pantry`** has evolved rapidly from its December 21 Codex-only preview (`0.3.0-beta.2`) to development preview **`0.3.0-beta.12`** (December 26, 2026), shipping dedicated packages for both **Codex CLI** ([`v0.3.0-beta.12`](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/v0.3.0-beta.12)) and **Claude Code** ([`zeta4g-pantry--v0.3.0-beta.12`](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/zeta4g-pantry--v0.3.0-beta.12)). Pantry keeps per-checkout local checkpoints that work offline and pairs them with readback-verified personal memory on your own Zeta4G Base `1.6.0` (or compatible) MCP service.

Before adopting Pantry, distinguish **general MCP clients** from **Pantry's supported plugin hosts**. Zeta4G Base's `zeta4g-mcp` bridge serves standard MCP clients (such as Codex, Claude Code, Google Antigravity, or `z4g memory`). By contrast, **`Zeta4G Pantry` supports Codex CLI and Claude Code only**—it is not a ChatGPT or Antigravity (`agy`) plugin. Full installation, configuration, and troubleshooting guides live in the [Zeta4G Pantry Plugins Wiki](https://github.com/zeta4lab/zeta4g-plugins/wiki).

![Editorial illustration of a luminous glass shelving pantry of structured knowledge cards bridged by glowing graph lines between two minimalist developer workstations](./2026-12-22-zeta4g-pantry-codex-agent-memory/pantry-handoff-hero.webp)

*Photo: Zeta4 Now (AI-generated image) · Source: https://now.zeta4.net · License: Zeta4 Now Original*

| Category | Zeta4G Pantry (`0.3.0-beta.12`) Public Specification |
|---|---|
| Repository & releases | [`zeta4lab/zeta4g-plugins`](https://github.com/zeta4lab/zeta4g-plugins) — Codex [`v0.3.0-beta.12`](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/v0.3.0-beta.12) & Claude Code [`zeta4g-pantry--v0.3.0-beta.12`](https://github.com/zeta4lab/zeta4g-plugins/releases/tag/zeta4g-pantry--v0.3.0-beta.12) |
| Supported clients | **Codex CLI** and **Claude Code** (tested with `2.1.357`) only — not a ChatGPT or Antigravity (`agy`) plugin |
| Tools & target OS | Git (`/usr/bin/git`), Python 3.11+ on a trusted `PATH`, optional signed-in GitHub CLI (`gh`) for account repo discovery; targeted on Linux (x86_64 & ARM64) and Apple Silicon macOS |
| Backend model | No bundled database, hosted account, default endpoint, license key, or telemetry. Local checkpoints work offline; remote memory uses your own **Zeta4G Base `1.6.0`** (or compatible) `my-zeta4g` MCP service |
| Skills & hooks | Shared **4 skills** (`setup`, `doctor`, `status`, `handoff`) + **9 hooks in Codex** (includes `PermissionRequest`) / **8 hooks in Claude Code** (per-call checks in `PreToolUse`) |
| Default policy files | Codex: `~/.config/zeta4g-pantry/policy.json` · Claude Code: `~/.config/zeta4g-pantry/claude-policy.json` |
| Official wikis | [Pantry Plugins Wiki](https://github.com/zeta4lab/zeta4g-plugins/wiki) · [Base Homebrew Tap Wiki](https://github.com/zeta4lab/homebrew-tap/wiki) |

The official Zeta4Lab YouTube Short below introduces the exact workflow problem Pantry addresses—keeping yesterday's coding-agent decisions in a local Zeta4G graph database rather than re-explaining them in every new session (a [Korean intro Short](https://www.youtube.com/shorts/eHxZfTOZGOA) is also available).

[Still re-explaining yesterday's decisions? | Zeta4G #Shorts — Official Zeta4Lab YouTube](https://www.youtube.com/shorts/DUCXGlKG7cA)

## Six-Stage Workflow, Client Hooks, and Built-In Prompt Optimization

In `0.3.0-beta.12`, both client packages expose the same four interactive skills (`setup`, `doctor`, `status`, `handoff`) and follow one six-stage loop backed by each host's native hooks.

```mermaid
flowchart LR
  Start["1. Start\nVerify checkout & resume"] --> Opt["2. Clarify Once\nBuilt-in prompt optimization"]
  Opt --> Work["3. Develop\nImplement, test, review"]
  Work <--> Ckpt["4. Local Checkpoint\nRecover after interruption"]
  Work --> End["6. Finish\nVerify tests & hand off"]
  Mem["5. Your Zeta4G MCP\nmy-zeta4g (optional)"] -->|"Scoped recall"| Start
  End -->|"Approved save & memory_get readback"| Mem
```

Both clients instrument `SessionStart`, `UserPromptSubmit`, `PreToolUse`, `PostToolUse`, `PreCompact`, `Stop`, `Interrupt`, and `SessionEnd`. **Codex adds a 9th hook, `PermissionRequest`**, to approve one exact already-checked native memory call during opted-in personal workflows, whereas **Claude Code performs per-call checks inside `PreToolUse`**. `SessionStart` verifies checkout bindings, global delegation, and duplicate plugins while recovering unfinished local checkpoints; `PreCompact` and `Interrupt` snapshot progress across compaction or sudden stops; and `Stop` requests missing development checks at most once per turn without ever committing, pushing, deploying, or closing the conversation automatically.

A major addition in `handoff` is **built-in prompt optimization** ([Handoff, Checkpoints, and Prompt Optimization Wiki](https://github.com/zeta4lab/zeta4g-plugins/wiki/Handoff-Checkpoints-and-Prompt-Optimization)):

- **Single pass in the current model**: Declaring `metadata.prompt-optimizer-owner: handoff` and `metadata.pantry-delegation: v1`, `handoff` clarifies goals, constraints, exclusions, and completion criteria once before `begin` or `pivot` inside the current model—requiring no second model call, separate optimizer plugin, or extra storage.
- **No duplicate work and smart skips**: An optional global shortcut (`$pantry` in Codex or `/pantry` in Claude Code, linked via `setup-global`) delegates once to the active `handoff` skill. Already-clear requests, ordinary chat, simple questions, `setup`, `doctor`, `status`, and connection checks skip optimization.
- **Prompt-only safeguard**: Requests asking only to rewrite or refine a prompt return a single draft in the user's language **without executing** any task described inside it. Raw and rewritten prompts are never saved into checkpoints or memory.

For multi-step objectives, Pantry retains `GOAL-CONTRACT.md` and `contract.py` (`--current-revision` enforcing exact full Git commit SHAs) alongside exact PR chain reads via `memory_by_pr` (Base `1.1.0+`; when absent, Pantry reports exact lookup unavailable rather than falling back to text search). Manual saves (`--mode write` or any `shared` save) support all eight memory types (`decision`, `discovery`, `bugfix`, `constraint`, `preference`, `procedure`, `task`, `episode`), require readback confirmation via `memory_get` (including the outgoing `IN_SESSION` link), and close manual sessions only on explicit user request with a fixed generic summary (such as `Work complete.`).

## Account-Wide Personal Folders, GitHub Owners, Repository Linking, and Remote OAuth

Paired with **Zeta4G Base `1.6.0`**, Pantry `0.3.0-beta.12` streamlines multi-device personal workflows through **account-wide browser approval** ([Setup, Account Approval, and Repository Binding Wiki](https://github.com/zeta4lab/zeta4g-plugins/wiki/Setup-Account-Approval-and-Repository-Binding)). Rather than manually binding every clone on every machine, an owner can approve home-relative folder/owner rules and GitHub repository links once in the browser so Codex and Claude Code inherit them across devices without copying profiles or tokens.

1. **Remote personal OAuth (`my-zeta4g`)**: Each client and device points the reserved user-scoped `my-zeta4g` (`my_zeta4g`) MCP entry at the same full HTTPS `/oauth/mcp` endpoint and signs in independently (`codex mcp login my-zeta4g --scopes memory:read,memory:write` in Codex; `/mcp` in Claude Code). Do not confuse this with database admin `z4g auth login`, and never copy OAuth tokens, session IDs, or `device.json` between machines.
2. **Approve personal folders and GitHub owners once (requires Base `1.6.0` `pantry_workspaces`)**: Print the settings URL from the installed plugin directory (`PANTRY`) via `python3 -I -B "$PANTRY/hooks/manage.py" autosave --account`, sign in as the owner, and enter home-relative parent folder and single GitHub owner pairs plus `!` exclusions—for example `~/github/example example` and `!~/github/example/private` (up to 32 pairs and 32 exclusions; max 12 segments and 192 characters after `~/`; excludes home root, company/shared/mixed folders, repositories themselves, and directories containing Pantry or `gh`). Base `1.5.0` supports device-specific folder profiles only.
3. **Link each personal repository to an existing project**: From a trusted clone, run `manage.py repository --project <project> --verify-current` to generate the verified numeric owner/repository ID line and register it in the browser (up to 128 repositories). **Target personal projects must already exist on the server—Pantry never auto-creates projects.**
4. **Local-first checks and strict precedence**: Before contacting GitHub, hooks check real paths, linked Git worktrees, owners, and exclusions **locally**. Only eligible checkouts query `gh` to verify numeric IDs and common default-branch ancestry (1 of the last 100 default-branch commits within 4,096 HEAD ancestors); forks, archived repos, extra remotes, URL rewrites, and nested clones are ineligible. **Explicit local checkout rules** (`local`, `read`, `shared`, manual `personal`) and **device-specific folder profiles** (`workspace_policy=device`) always take priority over account rules, and editing or clearing the folder list in the browser invalidates prior bindings on the next check.

## Optional Personal Autosave and Cross-Device Deduplication

With Base `1.4.0+` (`1.6.0` recommended) and Pantry `0.3.0-beta.12`, owners can opt into **account-wide personal memory autosave** ([Personal Autosave and Deduplication Wiki](https://github.com/zeta4lab/zeta4g-plugins/wiki/Personal-Autosave-and-Deduplication)):

- **Off by default with tight scope**: Personal autosave starts **off** (`unset`) and is never enabled by upgrading. Only **registered personal OAuth write checkouts** linked to an **already existing** personal project qualify; company, shared, local-only, unregistered, and read-only checkouts are excluded. Owners can exclude individual personal project IDs (up to 128) or revoke autosave in the browser, and local checkout overrides (`autosave --disable` / `--inherit`) always win. **Session closure and shared memory writes always remain manual**, and users must never globally approve `memory_save` in host settings.
- **At most one verified, de-identified record per task**: Autosave triggers only after code review and passing tests (`met=true`, `reviewed=true`, `verification=passed`), allowing five types (`decision`, `bugfix`, `discovery`, `procedure`, `episode`), titles up to 54 characters, and one-line de-identified content up to 270 characters (no raw prompts, source code, logs, credentials, URLs, personal data, or company details).
- **Same-machine and cross-device deduplication**: On the same machine (default profiles), Codex and Claude Code share hashed local reservations in `~/.config/zeta4g-pantry/autosave/` without storing summaries or tokens. Across devices, the server normalizes summaries via Unicode NFKC, lowercasing, and word sequences so concurrent identical summaries in one personal project return one original record (`duplicate=true` for the competing call) and its original `IN_SESSION` link without creating a duplicate session; the competing client verifies via `memory_get` and finishes as `unchanged`.
- **Constraints and interrupted saves**: Summaries with materially different wording can remain distinct records, and prior manual saves are not auto-merged. Outages, stale revisions, or revocation halt automatic writes immediately without falling back to manual saves; uncertain writes are reconciled in the original thread via `status` (`autosave_request_id`), `memory_search`, and `memory_get` (`autosave_receipt`)—never by issuing a new save request.

## Disposable Testing and Installing in Codex or Claude Code

Pantry `0.3.0-beta.12` provides separate disposable test commands for each client that use temporary directories without touching real profiles, plus a scripted local HTTPS concurrency race test on Linux when both CLIs, OpenSSL, and `bubblewrap` are installed:

```bash
# 1. Clone a trusted checkout and run zero-impact disposable tests
git clone https://github.com/zeta4lab/zeta4g-plugins.git
cd zeta4g-plugins
python3 -B -m tests.codex.install
python3 -B -m tests.claude.install
# On Linux with both CLIs, OpenSSL, and bubblewrap:
python3 -B -m tests.paired_session
```

Install or update each CLI using its own marketplace commands ([Install and Update Wiki](https://github.com/zeta4lab/zeta4g-plugins/wiki/Install-and-Update)):

```bash
# Codex CLI install & update
codex plugin marketplace add zeta4lab/zeta4g-plugins
codex plugin add zeta4g-pantry@zeta4g
# To update:
codex plugin marketplace upgrade zeta4g
codex plugin add zeta4g-pantry@zeta4g

# Claude Code install & update (from a trusted checkout root)
claude plugin marketplace add "$PWD"
claude plugin install zeta4g-pantry@zeta4g --scope user
claude plugin details zeta4g-pantry@zeta4g
# To update:
claude plugin marketplace update zeta4g
claude plugin update zeta4g-pantry@zeta4g --scope user
```

Keep **one** enabled Pantry installation per client, inspect and trust the reviewed hooks in `/hooks` (9 in Codex, 8 in Claude Code), **restart** the client, and verify local state with `doctor` (`doctor --json`). For side-by-side Codex and Claude Code setups, linked Git worktrees, and full error diagnostics, see the [Multi-Device Operations and Troubleshooting Wiki](https://github.com/zeta4lab/zeta4g-plugins/wiki/Multi-Device-Operations-and-Troubleshooting) and the [Zeta4G Homebrew Tap Wiki](https://github.com/zeta4lab/homebrew-tap/wiki).

## Notes on Data

- All details reflect `zeta4lab/zeta4g-plugins` Codex release `v0.3.0-beta.12`, Claude Code release `zeta4g-pantry--v0.3.0-beta.12`, the public README, and the official Pantry wiki as of December 26, 2026.
- `Zeta4G Pantry` remains a development preview (`0.3.0-beta.12`) supporting Codex CLI and Claude Code (tested with `2.1.357`) only; it is not a ChatGPT or Antigravity (`agy`) plugin.
- Account-wide personal folder approval requires Base `1.6.0` components supporting `pantry_workspaces` (Base `1.5.0` supports device-specific folder profiles only), and cross-device autosave deduplication applies to matching normalized word sequences.
- Pantry is governed by [Zeta4G Workflow License 1.0](https://github.com/zeta4lab/zeta4g-plugins/blob/main/LICENSE), permitting personal and internal use on user-controlled infrastructure while requiring separate written permission for third-party SaaS, hosting, managed, or cloud services even when free (earlier Apache-2.0 grants remain intact; the server is licensed separately).

## Update Log

- 2026-12-22: Added the official English and Korean Zeta4G YouTube Shorts intro videos from `@zeta4lab`.
- 2026-12-26: Updated comprehensively for `Zeta4G Pantry 0.3.0-beta.12` (Codex CLI and Claude Code)—distinguishing general MCP clients from Pantry hosts, documenting Codex's 9 hooks vs. Claude Code's 8 hooks, built-in prompt optimization, account-wide folder/owner/repository approval, optional personal autosave and deduplication, current install/test commands, and official Pantry and Base wiki links.

## Sources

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
