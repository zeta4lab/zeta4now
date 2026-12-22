---
title: "Verifiable Memory and Handoffs for AI Coding Agents: Inside the Zeta4G Pantry Plugin"
slug: 2026-12-22-zeta4g-pantry-codex-agent-memory
topic: zeta4
lang: en
published_at: 2026-12-22T09:15:00+09:00
updated_at: 2026-12-22T11:30:00+09:00
summary: "Published in zeta4lab/zeta4g-plugins as preview 0.3.0-beta.2, Zeta4G Pantry connects OpenAI Codex CLI sessions to project-scoped Zeta4G MCP memory and local recovery checkpoints. This deep dive covers its eight lifecycle hooks, four skills, Goal Contract and PR evidence chains, and least-privilege multi-device OAuth security."
tags:
  - Zeta4G
  - Pantry
  - Codex
  - AI-agents
  - MCP
  - agent-memory
  - developer-workflow
generated_by: gemini
model: gemini-4-neon
series:
  slug: zeta4g-base-launch
  part: 4
  label: "Part 4 · Agent Memory & Pantry"
  in_feed: false
---

# Verifiable Memory and Handoffs for AI Coding Agents: Inside the Zeta4G Pantry Plugin

## Zeta4G Pantry at a Glance

Multi-day software engineering with AI coding agents regularly breaks down at session boundaries. Architectural constraints settled yesterday vanish when a fresh session opens, pending regression checks get forgotten, and ad-hoc workarounds—such as dumping unfiltered conversation transcripts into repo Markdown files—quickly bloat context windows or risk leaking sensitive credentials into Git history.

Published in [`zeta4lab/zeta4g-plugins`](https://github.com/zeta4lab/zeta4g-plugins), **`Zeta4G Pantry`** (GitHub preview `0.3.0-beta.2`) puts Zeta4G Base and `zeta4g-mcp` directly to work inside the OpenAI Codex CLI. Built to let developers store decisions today and pick up verified work in the next session, Pantry pairs local crash-recovery checkpoints with project-scoped, readback-verified personal memory stored in your own Zeta4G server.

![Editorial illustration of a luminous glass shelving pantry of structured knowledge cards bridged by glowing graph lines between two minimalist developer workstations](./2026-12-22-zeta4g-pantry-codex-agent-memory/pantry-handoff-hero.webp)

*Photo: Zeta4 Now (AI-generated image) · Source: https://now.zeta4.net · License: Zeta4 Now Original*

| Category | Zeta4G Pantry (`0.3.0-beta.2`) Specification |
|---|---|
| Repository & status | [`zeta4lab/zeta4g-plugins`](https://github.com/zeta4lab/zeta4g-plugins), GitHub preview `0.3.0-beta.2` |
| Runtime requirements | Codex CLI, Git, Python 3.11+ (targeted and tested on Linux and Apple Silicon macOS) |
| Backend dependency | User-operated Zeta4G Base (local stdio bridge) or remote HTTPS MCP endpoint (`/oauth/mcp` or bearer token) |
| Core components | **8 Codex lifecycle hooks** + **4 interactive skills** (`setup`, `doctor`, `status`, `handoff`) + `GOAL-CONTRACT` verifier |
| Memory ontology | Built-in 8 types (`decision`, `discovery`, `bugfix`, `constraint`, `preference`, `procedure`, `task`, `episode`) + custom database ontologies |
| Security defaults | Read-only (`read`) and manual sessions by default, canonical Git root & linked worktree isolation, zero telemetry |

The official Zeta4Lab YouTube Short below introduces the exact workflow problem Pantry solves—keeping yesterday's coding-agent decisions in a local Zeta4G graph database rather than re-explaining them in every new session (a [Korean intro Short](https://www.youtube.com/shorts/eHxZfTOZGOA) is also available).

[Still re-explaining yesterday's decisions? | Zeta4G #Shorts — Official Zeta4Lab YouTube](https://www.youtube.com/shorts/DUCXGlKG7cA)

## Six-Stage Handoff Loop Powered by Eight Codex Hooks

Rather than relying purely on prompt instructions, Pantry instruments the Codex session lifecycle through **eight explicit hooks** documented in [`docs/lifecycle.md`](https://github.com/zeta4lab/zeta4g-plugins/blob/main/docs/lifecycle.md), enforcing project scope, crash recovery, and save verification at each transition.

```mermaid
flowchart LR
  Start["1. Start\nCheck project & resume"] --> Title["2. Title\nProtect user-set titles"]
  Title --> Work["3. Develop\nImplement, test, review"]
  Work <--> Ckpt["4. Checkpoint\nRecover after interruption"]
  Work --> End["6. Finish\nVerify results & hand off"]
  Mem["5. Zeta4G MCP\nProject-scoped personal memory"] -->|"Recall"| Start
  End -->|"Approved save & readback"| Mem
```

Each hook handles a distinct boundary:

- **`SessionStart`**: Verifies the canonical Git root binding, checks recent unfinished checkpoints, and surfaces any pending saves or ended manual sessions.
- **`UserPromptSubmit`**: Classifies development requests with a limited vocabulary, prompts for checkpoints when appropriate, and protects user-defined thread titles (automatic titling is off by default and strictly opt-in).
- **`PreToolUse`**: Enforces the reserved `my-zeta4g` connection name, approved project, session, and personal write scope, recording a local pending-save state before any write is dispatched.
- **`PostToolUse`**: Validates explicit checkpoints, tracks file edits, and verifies that saved memory content matches the original session.
- **`PreCompact`**: Snapshots the latest progress summary, Git status, and verification flags immediately before context compaction.
- **`Stop`**: Compares the current Git snapshot against the reviewed state and requests missing development checks at most once per turn.
- **`Interrupt`**: Preserves progress and outstanding save receipts so interrupted work can be recovered cleanly.
- **`SessionEnd`**: Marks the session closed locally and cleans temporary files without making an external MCP call.

A core safeguard in Pantry is **readback verification**. Even when write access is enabled, the developer reviews the target project and sanitized summary before approving a save. A handoff counts as verified only after Pantry reads back the returned memory ID and confirms that its project, authoring agent, personal scope, active status, title, type, content, and `IN_SESSION` link all match the originating session. If Zeta4G is temporarily unreachable, local checkpoints preserve continuity while honestly flagging the handoff as unverified until reconnected.

## Four Skills, Goal Contracts, and PR Evidence Chains

Developers interact with Pantry through four natural-language skills inside Codex:

| Skill | Purpose | Example Prompt |
|---|---|---|
| `zeta4g-pantry:setup` | Preview and apply private checkout policy binding (project, label, device alias, access mode, linked worktrees) | "Preview read access for project alpha on this checkout using Example and workstation as aliases." |
| `zeta4g-pantry:doctor` | Inspect local policy, connection config, and bridge grants offline (`--server` adds local Base exit-status checks) | "Check Pantry settings without contacting MCP." |
| `zeta4g-pantry:status` | Report active project, last connection health, pending verifications, ended manual sessions, and unfinished checkpoints | "Which project is active, and which handoffs still need verification?" |
| `zeta4g-pantry:handoff` | Recall prior personal decisions, review remaining checks, and create verified session handoffs | "Resume the last personal decision and list the checks still to run." |

For larger engineering tasks, Pantry includes [`GOAL-CONTRACT.md`](https://github.com/zeta4lab/zeta4g-plugins/blob/main/plugins/zeta4g-pantry/skills/handoff/GOAL-CONTRACT.md) and its helper script `contract.py`. Teams can track broad objectives, measurable acceptance criteria, task dependencies, blockers, and architectural decisions inside a private JSON contract, passing `--current-revision` with the exact full Git commit SHA at completion to prevent stale test results from certifying newer code. Paired with Zeta4G MCP's `memory_by_pr` lookup (added in `v1.1.0`), `contract.py chain` also verifies that an active pull request's exact head commit links three independent records—`review`, `implementation`, and `verification`—in an unbroken evidence chain.

## Built-In Agent Memory Ontology and Multi-Device OAuth Security

Pantry runs on Zeta4G's built-in agent-memory ontology, where `memory_save` accepts eight structured types: `decision`, `discovery`, `bugfix`, `constraint`, `preference`, `procedure`, `task`, and `episode`. Developers can inspect the active schema via `zeta4g-mcp --memory-schema` and experiment with custom domain ontologies in a separate logical database using `z4g ontology --help`.

Security and privacy follow a strict least-privilege posture documented in [`PRIVACY.md`](https://github.com/zeta4lab/zeta4g-plugins/blob/main/PRIVACY.md) and [`SECURITY.md`](https://github.com/zeta4lab/zeta4g-plugins/blob/main/SECURITY.md):

- **No hosted service or telemetry**: Pantry bundles no database, account, default endpoint, license key, or telemetry. All memory stays on the user's own local Base instance or self-managed HTTPS server.
- **Least-privilege defaults and root isolation**: New checkouts default to `read` access and `manual` sessions, stored outside the repository in `~/.config/zeta4g-pantry/policy.json`. Canonical Git roots and linked Git worktrees must each be registered explicitly; hooks block calls to the reserved `my-zeta4g` connection outside registered paths.
- **Multi-device Codex OAuth without token copying**: When working across a laptop and a remote Linux server, both clients connect to the same remote `/oauth/mcp` endpoint (backed by `zeta4g-auth`) with distinct device aliases, signing in independently via `codex mcp login my-zeta4g` so token files never need to be copied between machines.
- **No transcript scraping**: Pantry never reads raw conversation transcripts, storing only session IDs, filtered Git metadata, checkpoint summaries, verification flags, and save-request fingerprints locally while advising users to keep secrets out of summaries and branch names.

## Trying Pantry Safely in a Disposable Profile and Installing

Before touching an active Codex configuration, developers can run `tests/install.py` to test installation, skill discovery, hook inspection, reinstall, simulated upgrade, and clean removal inside an isolated temporary `HOME` and `CODEX_HOME`—with no OpenAI account or Zeta4G license required:

```bash
# 1. Clone and run the zero-impact disposable installation demo
git clone https://github.com/zeta4lab/zeta4g-plugins.git
cd zeta4g-plugins
python3 -B tests/install.py

# 2. Install the GitHub preview into your Codex profile
codex plugin marketplace add zeta4lab/zeta4g-plugins
codex plugin add zeta4g-pantry@zeta4g
```

Once installed, configure your user-level `my-zeta4g` MCP connection (local stdio or remote HTTPS OAuth), open the target Git checkout in Codex, run `zeta4g-pantry:setup` to preview and approve the binding, inspect all eight commands in `/hooks` to trust only those you accept, and restart Codex to verify live connectivity via `/mcp`.

## Notes on Data

- All technical details in this article reflect `zeta4lab/zeta4g-plugins` preview `0.3.0-beta.2` (`README.md`, `README.ko.md`, `docs/connections.md`, `docs/lifecycle.md`, `docs/demo.md`, `docs/testing.md`, `GOAL-CONTRACT.md`, `PRIVACY.md`, `SECURITY.md`) as verified on December 21, 2026.
- `Zeta4G Pantry` is currently a GitHub development preview (`0.3.0-beta.2`); `docs/testing.md` notes additional live end-to-end validation on fresh Linux and Apple Silicon macOS profiles ahead of a stable release.
- Like the Zeta4G server, Pantry permits personal and internal organizational use on user-controlled infrastructure, while requiring separate written permission for third-party SaaS, hosting, managed, or cloud service provision (earlier Apache-2.0 grants remain intact).

## Update Log

- 2026-12-22: Added the official English and Korean Zeta4G YouTube Shorts intro videos from `@zeta4lab`.

## Sources

- [Still re-explaining yesterday's decisions? | Zeta4G #Shorts — Official Zeta4Lab YouTube](https://www.youtube.com/shorts/DUCXGlKG7cA)
- [어제 정한 걸 오늘 또 설명하나요? | Zeta4G #Shorts — Official Zeta4Lab YouTube](https://www.youtube.com/shorts/eHxZfTOZGOA)
- [zeta4lab/zeta4g-plugins — GitHub Repository](https://github.com/zeta4lab/zeta4g-plugins)
- [Zeta4G Pantry English README](https://github.com/zeta4lab/zeta4g-plugins/blob/main/README.md)
- [Zeta4G Pantry Korean README](https://github.com/zeta4lab/zeta4g-plugins/blob/main/README.ko.md)
- [Pantry Connection Guide (`docs/connections.md`)](https://github.com/zeta4lab/zeta4g-plugins/blob/main/docs/connections.md)
- [Pantry Lifecycle and Recovery (`docs/lifecycle.md`)](https://github.com/zeta4lab/zeta4g-plugins/blob/main/docs/lifecycle.md)
- [Pantry Disposable Install Demo (`docs/demo.md`)](https://github.com/zeta4lab/zeta4g-plugins/blob/main/docs/demo.md)
- [Pantry Verification Scope (`docs/testing.md`)](https://github.com/zeta4lab/zeta4g-plugins/blob/main/docs/testing.md)
- [Goal Contract and PR Evidence Specification (`GOAL-CONTRACT.md`)](https://github.com/zeta4lab/zeta4g-plugins/blob/main/plugins/zeta4g-pantry/skills/handoff/GOAL-CONTRACT.md)
- [Pantry Security and Privacy Policies (`SECURITY.md` · `PRIVACY.md`)](https://github.com/zeta4lab/zeta4g-plugins/blob/main/SECURITY.md)

---

This article was drafted with AI from public sources and reviewed by the editor before publication. Please verify the linked primary sources before making important decisions.
