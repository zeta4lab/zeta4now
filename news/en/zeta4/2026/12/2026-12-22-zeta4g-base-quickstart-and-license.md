---
title: "Getting Started with Zeta4G Base: Homebrew Setup, the 365-Day Card-Free Trial, and GraphRAG Indexing"
slug: 2026-12-22-zeta4g-base-quickstart-and-license
topic: zeta4
lang: en
published_at: 2026-12-22T09:10:00+09:00
summary: "A practical developer walkthrough of installing Zeta4G Base v1.3.0 via Homebrew on Apple Silicon or Linux, completing email registration for the 365-day card-free trial, running local or background services, indexing local docs with zeta4g-index, connecting MCP clients, and understanding Registered Use License 1.3."
tags:
  - Zeta4G
  - Homebrew
  - quickstart
  - licensing
  - GraphRAG
  - MCP
  - openCypher
generated_by: gemini
model: gemini-4-neon
series:
  slug: zeta4g-base-launch
  part: 3
  label: "Part 3 · Hands-On & Licensing Guide"
  in_feed: false
---

# Getting Started with Zeta4G Base: Homebrew Setup, the 365-Day Card-Free Trial, and GraphRAG Indexing

## Installation, Enrollment, and Lifecycle at a Glance

Installing Zeta4G Base via Homebrew takes a developer from an empty terminal to a registered single-node graph, full-text, and vector server in just a few commands. Base supports **Apple Silicon Macs (ARM64), Linux ARM64, and Linux x86_64**; Intel Macs are not supported.

![Warm studio editorial illustration of a minimalist workstation indexing translucent document cards into a glowing local database and emerald knowledge graph](./2026-12-22-zeta4g-base-quickstart-and-license/terminal-workspace.webp)

*Photo: Zeta4 Now (AI-generated image) · Source: https://now.zeta4.net · License: Zeta4 Now Original*

```mermaid
flowchart LR
  Step1["1. Homebrew Install\nbrew install zeta4lab/tap/zeta4g"] --> Step2["2. Init & Enroll\nz4g server init & z4g setup"]
  Step2 --> Step3["3. 365-Day Free Trial\nNo card required · Auto-renewed signature"]
  Step3 --> Choice{"At Trial End"}
  Choice -->|"Opt-in Subscription"| Sub["US$5 or ₩7,000 / month\n(per device via Polar)"]
  Choice -->|"No Payment Added"| Rec["Zero automatic charge\nRecovery mode: read, backup & export"]
```

## Step 1: Install via Homebrew and Register Base

If a local Homebrew tap cache still holds an older Linux-ARM64-only Formula, run `brew update` first so Homebrew pulls the multi-platform `v1.3.0` definition. Run the commands below under the user account that will operate the server:

```bash
brew update
brew install zeta4lab/tap/zeta4g
z4g server init --edition base
z4g setup
z4g setup --status
```

During `z4g setup`, review the [server license terms](https://license.zeta4.net/terms) and [registration privacy notice](https://license.zeta4.net/privacy), choose a future billing currency (`USD` or `KRW`), and confirm consent for the international transfer required by Polar to administer the trial. Enter your email address and paste the resulting sign-in link strictly into the same terminal that requested it—never forward the link or pass it as a shell argument.

Homebrew stores server data, configuration, and enrollment records under `$(brew --prefix)/var/zeta4g`, separate from standalone `~/.zeta4g` installations. Verify any explicit `ZETA4G_HOME` environment variable before running `z4g setup`. When upgrading an existing installation, back up data and stop the service first, then run `brew update && brew upgrade zeta4lab/tap/zeta4g`, keeping existing data directories and any legacy internal v1 registrations intact.

## Step 2: Local Development Testing vs. Background Service

To verify queries immediately in a local development loop, Zeta4G provides a loopback-only `local-test` profile (never use `--no-auth` on a network-accessible or production server):

```bash
export ZETA4G_HOME="$(brew --prefix)/var/zeta4g"

# Start loopback-only local development server
zeta4gd --profile local-test --no-auth

# In another terminal, run openCypher queries via z4g shell
export ZETA4G_RUNTIME_PROFILE=local-test
z4g shell "CREATE (p:Project {name: 'Zeta4G'}) RETURN p"
z4g shell
```

For persistent operation, configure authentication and TLS 1.3 inside `$(brew --prefix)/var/zeta4g/config/server.toml` and launch the managed background service:

```bash
brew services start zeta4g
```

While running, the server automatically refreshes its signed v2 license file (valid for up to seven days with up to three additional days of offline grace). Default ports are `9044` (HTTP/HTTPS), `9045` (Bolt/Bolt TLS), and `9046` (gRPC/gRPC TLS).

## Step 3: GraphRAG Indexing and MCP Client Integration

The bundled `zeta4g-index` binary turns local Markdown documentation or source folders into searchable GraphRAG indexes, supporting incremental reindexing and query embedding checks straight from the terminal:

```bash
# Ingest a local docs directory in GraphRAG mode
zeta4g-index dir ./docs --pattern '*.md' --database zeta4g --index knowledge --mode graphrag

# Preview an incremental reindex after editing files
zeta4g-index reindex ./docs --strategy incremental --dry-run

# Inspect query embedding output
zeta4g-index embed "search query" --json
```

To expose the graph and agent memory to AI coding tools such as Codex, Claude Code, or Google Antigravity, register `zeta4g-mcp` as an on-demand stdio bridge in the client configuration, or pair it with `zeta4g-auth` for remote HTTPS `/oauth/mcp` access. A local development stdio configuration looks like this:

```text
command: $(brew --prefix)/opt/zeta4g/bin/zeta4g-mcp
args:    ["--server-url", "http://127.0.0.1:9044", "--edition", "base", "--profile", "local-test", "--no-auth"]
```

For production or multi-device setups, replace `--no-auth` with TLS and project-scoped grants. On remote OAuth endpoints, first-time clients default to read-only access unless write permissions are explicitly requested and approved by the owner.

## Understanding Registered Use License 1.3, Billing, and Privacy

Before adopting a source-private binary database, engineering teams need clarity on trial terms, deployment boundaries, telemetry, and exit rights. Below is a concise summary of the [Zeta4G Base Edition guide](https://license.zeta4.net/base/en/) and [Registered Use License 1.3](https://github.com/zeta4lab/homebrew-tap/blob/main/licenses/Registered-Use-1.3.txt).

| Topic | Official Terms Summary |
|---|---|
| Free trial | **365 days per registered device** starting from Polar enrollment confirmation; no payment card required and no charge when the trial ends |
| Optional subscription | **US$5 or ₩7,000 per device per month**, locked to the currency chosen at enrollment regardless of display language |
| Expiry & recovery mode | Subscribing within **14 days** after trial expiry resumes immediately with first billing; even when expired, **recovery mode** allows reading, backing up, and exporting existing data |
| Permitted deployment | Personal or internal organizational use on devices and **self-controlled remote or cloud infrastructure**; employees and contractors may operate it on the registered user's behalf |
| Commercial hosting restriction | Providing Zeta4G or its functionality to third parties as **SaaS, hosting, a managed service, or a cloud service** (free or paid, including via APIs or plugins) requires separate written permission |
| Telemetry & privacy | No database contents, queries, documents, or ongoing usage telemetry are transmitted for licensing or billing; signed licenses verify offline |
| Open-source components | Homebrew tap definitions (`zeta4lab/homebrew-tap`), client CLI & protocol contracts (`zeta4lab/zeta4g-tools`), and Rust Bolt driver (`zeta4lab/zeta4g-driver`) remain Apache-2.0 |

Subscription billing and cancellation are handled by Polar Software, Inc. through the [My license portal](https://license.zeta4.net/account/en/). Reinstalling, changing email addresses, or renewing a signed license does not restart the 365-day trial, and license renewal never authorizes payment.

## Notes on Data

- All commands, paths, and license rules reflect `zeta4lab/homebrew-tap` `v1.3.0` (`Formula/zeta4g.rb`, `README.md`) and `license.zeta4.net/base/en/` as verified on December 21, 2026.
- Server `v1.0.1` and newer releases use `Registered Use License 1.3`, while `v1.0.0` retains its original `Registered Use License 1.2` terms.
- Production deployments should configure TLS certificates, JWT signing keys, and firewall boundaries according to internal security policies rather than using the `local-test` profile.

## Sources

- [Zeta4G Base Edition Installation & Subscription Guide (English)](https://license.zeta4.net/base/en/)
- [Zeta4G Base Edition Guide (Korean)](https://license.zeta4.net/base/ko/)
- [zeta4lab/homebrew-tap README](https://github.com/zeta4lab/homebrew-tap)
- [Homebrew Formula (`Formula/zeta4g.rb`)](https://github.com/zeta4lab/homebrew-tap/blob/main/Formula/zeta4g.rb)
- [Zeta4G Registered Use License 1.3](https://github.com/zeta4lab/homebrew-tap/blob/main/licenses/Registered-Use-1.3.txt)
- [Zeta4G Server License Terms](https://license.zeta4.net/terms)
- [Zeta4G Registration Privacy Notice](https://license.zeta4.net/privacy)
- [zeta4lab/zeta4g-plugins Homebrew Setup Guide](https://github.com/zeta4lab/zeta4g-plugins/blob/main/docs/homebrew.md)

---

This article was drafted with AI from public sources and reviewed by the editor before publication. Please verify the linked primary sources before making important decisions.
