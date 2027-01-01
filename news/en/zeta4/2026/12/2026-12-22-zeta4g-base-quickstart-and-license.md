---
title: "Getting started with Zeta4G Base v1.11.0 in a separate test home"
slug: 2026-12-22-zeta4g-base-quickstart-and-license
topic: zeta4
lang: en
published_at: 2026-12-22T09:10:00+09:00
updated_at: 2027-01-01T15:11:29+09:00
summary: "Install Zeta4G Base v1.11.0 on Apple Silicon or Linux and try Cypher and GraphRAG in a separate home. Existing installations need a backup and a restart plan, including an ontology update for agent memory."
tags:
  - Zeta4G
  - Homebrew
  - quickstart
  - licensing
  - GraphRAG
  - MCP
  - openCypher
generated_by: codex
model: gpt-6
series:
  slug: zeta4g-base-launch
  part: 3
  label: "Part 3 · Hands-On & Licensing Guide"
  in_feed: false
---

# Getting started with Zeta4G Base v1.11.0 in a separate test home

## Installation, Enrollment, and Lifecycle at a Glance

Zeta4G Base `v1.11.0` is distributed exclusively via the official Homebrew Tap (`zeta4lab/homebrew-tap`) for **Apple Silicon Macs (ARM64), Linux ARM64, and Linux x86_64** (Intel Macs are unsupported). A developer can go from a fresh terminal to a registered single-node graph, full-text, and vector database in a few verified commands, while complete production TLS/mTLS checklists and troubleshooting matrices live in the [Zeta4G Homebrew Tap Wiki](https://github.com/zeta4lab/homebrew-tap/wiki).

![Warm studio editorial illustration of a minimalist workstation indexing translucent document cards into a glowing local database and emerald knowledge graph](./2026-12-22-zeta4g-base-quickstart-and-license/terminal-workspace.webp)

*Photo: Zeta4 Now (AI-generated image) · Source: https://now.zeta4.net · License: Zeta4 Now Original*

```mermaid
flowchart LR
  Step1["1. Homebrew Install\nbrew install zeta4lab/tap/zeta4g"] --> Step2["2. Init & Enroll\nz4g server init & z4g setup"]
  Step2 --> Step3["3. 365-Day Free Trial\nNo card required · Auto-renewed lease"]
  Step3 --> Choice{"At Trial End"}
  Choice -->|"Opt-in Subscription"| Sub["US$5 or ₩7,000 / month\n(per device via Polar)"]
  Choice -->|"No Payment Added"| Rec["Zero automatic charge\nRecovery mode: read, backup & export"]
```

## Step 1: Install via Homebrew and Register Base (`z4g setup`)

Run the installation commands under your regular user account (never as root) and verify all five binaries. If a local tap still holds an older Linux-ARM64-only Formula, `brew update` refreshes it first:

```bash
brew update
brew install zeta4lab/tap/zeta4g
zeta4gd --version && z4g --version && zeta4g-mcp --version && zeta4g-index --version && zeta4g-auth --version
```

`zeta4g-auth` has been bundled since Base `1.2.0` for optional self-hosted remote OAuth setups, and installing the formula does not start `zeta4gd` or `zeta4g-auth` automatically.

Homebrew defaults `ZETA4G_HOME` to `$(brew --prefix)/var/zeta4g` (permissions `0700`), separate from any standalone `~/.zeta4g` directory. For this tutorial, choose a dedicated, unused test home (the example is `$HOME/.zeta4g-quickstart`). If that directory already exists, choose a different unused path and use it consistently. Initialize it and obtain a valid registration for this test environment; if you cannot do so independently, do not run the test on an operating home:

```bash
export ZETA4G_HOME="$HOME/.zeta4g-quickstart"
z4g server init --edition base
z4g setup
z4g setup --status
```

During `z4g setup`, choose a billing currency (`USD` or `KRW`), review the [server license terms](https://license.zeta4.net/terms) and [registration privacy notice](https://license.zeta4.net/privacy), explicitly confirm the international transfer notice (`yes`), enter your email, and paste the verification link into the **same terminal**. `z4g setup` writes the signed lease (`lease.json`) and device installation key (`install.pk8`) under `$ZETA4G_HOME/license-v2/`. Keep that directory private and backed up off-host, and leave any existing legacy internal v1 `registration.json` files untouched.

## Step 2: Run Local Testing (`local-test`) Without Touching an Operating Home

Before running a local test server, keep **test and operating environments strictly separate**. As emphasized in the [Local Quickstart and Graph Queries Wiki](https://github.com/zeta4lab/homebrew-tap/wiki/Local-Quickstart-and-Graph-Queries), `$(brew --prefix)/var/zeta4g` is also the `brew services` home. **If that directory already contains databases or serves an operating instance, do not run `local-test --no-auth` or `z4g server init` against it.** Choose a separate, unused test home with its own valid registration and free loopback ports, never copy operating registration keys or stop a live service just to try an example, and never pass `--clean -y` against a directory containing data you want to keep.

Equally important: Zeta4G Base defaults to the `production` security profile, and **a `local-test` storage directory cannot be switched in place to `production` (`SV-AUDIT-002`).** To move data from `local-test` to production, export a JSON snapshot and import it into a fresh `production` home.

After initializing and registering the dedicated test home in Step 1, with free default loopback ports (`9044`, `9045`, `9046`), start Base and run OpenCypher queries (using the exact same `ZETA4G_HOME` in both terminals):

```bash
# Terminal 1: Start loopback-only local test server in an unused test home
export ZETA4G_HOME="$HOME/.zeta4g-quickstart"
zeta4gd --profile local-test --no-auth

# Terminal 2: Match the same test home and local-test profile
export ZETA4G_HOME="$HOME/.zeta4g-quickstart"
export ZETA4G_RUNTIME_PROFILE=local-test
z4g shell "CREATE (n:Person {name: 'Ada'}) RETURN n.name"
z4g shell "MATCH (n:Person) RETURN n.name LIMIT 10"
```

You can also manage a local background test process with `z4g server start --profile local-test --no-auth` and `z4g server status`, or format output with `z4g shell --format json` and `--database`. Official Python (`neo4j`) and Node.js (`neo4j-driver`) Bolt drivers connect directly to `neo4j://127.0.0.1:9045`, and Rust applications can use the standalone [zeta4g-driver 0.2.0](https://crates.io/crates/zeta4g-driver/0.2.0) (specify port `9045` explicitly; live test evidence is for Linux ARM64 Base `1.5.0`, not a full Base `1.11.0` interoperability claim).

For persistent `production` deployments using Homebrew services, initialize the separate Homebrew service home (`$(brew --prefix)/var/zeta4g`) only if it is new with TLS/mTLS certificates and CRLs, an Ed25519 JWT signing key, four 32-byte data-protection keys, an encrypted volume marker, and a one-time bootstrap credential (`/auth/bootstrap/complete`), then run `brew services start zeta4g` (`brew services` manages `zeta4gd` only, not `zeta4g-mcp` or `zeta4g-auth`). Keep the three CLI authentication commands distinct:

- **`z4g setup`**: Base device registration, manual renewal (`--renew`), and hardware transfer (`--transfer`).
- **`z4g auth login`**: Authenticates to `zeta4gd`'s database endpoint (`:9044`) to save gRPC/Bolt credentials for `z4g admin`, `z4g ontology`, and `z4g shell`.
- **`z4g memory login`**: Authenticates to a remote HTTPS MCP OAuth endpoint (`/oauth/mcp`), separate from Codex/Claude Code `my-zeta4g` sign-ins.

See the [Local Quickstart and Graph Queries Wiki](https://github.com/zeta4lab/homebrew-tap/wiki/Local-Quickstart-and-Graph-Queries) for full production prerequisites and `/health` and `/metrics` endpoints.

## Step 3: GraphRAG Indexing, Search, and MCP Client Integration

The bundled `zeta4g-index` binary turns local Markdown folders into GraphRAG indexes, previews incremental updates, generates matching query embeddings, and pairs with `z4g search` straight from the terminal:

```bash
# Ingest a local docs directory in GraphRAG mode
zeta4g-index dir ./docs --pattern '*.md' --database zeta4g --index knowledge --mode graphrag

# Preview an incremental reindex after editing files
zeta4g-index reindex ./docs --pattern '*.md' --strategy incremental --dry-run

# Generate a query embedding with the configured embedding provider
zeta4g-index embed "atomic MVCC snapshot GraphRAG"

# Run a BM25 full-text query against the ingested index
z4g search fulltext --database zeta4g --index-name knowledge --query "notebook" --json
```

Since `v1.3.1`, `zeta4g-index git git@github.com:org/private-repo --allow-ssh --branch main` also supports private Git repositories over SSH using `ssh-agent` and `~/.ssh/known_hosts` (scheduled jobs do not support SSH URLs). For API-key-free offline defaults (`local`/`local-hash` and `local-rules`) and per-database ontology commands, consult the [CLI, Ontology, Search, and Index Wiki](https://github.com/zeta4lab/homebrew-tap/wiki/CLI-Graph-Ontology-Search-and-Index).

To connect general MCP clients (such as Codex, Claude Code, or Google Antigravity) to a local test server, register `zeta4g-mcp` as an on-demand stdio bridge. Because `zeta4g-mcp` defaults to `--profile production`, pass `--profile local-test --no-auth` for local loopback testing:

```json
{
  "mcpServers": {
    "zeta4g": {
      "command": "zeta4g-mcp",
      "args": ["--server-url", "http://127.0.0.1:9044", "--edition", "base", "--profile", "local-test", "--no-auth"]
    }
  }
}
```

Running `zeta4g-mcp` without `--memory-policy`, `--personal-memory`, or `--memory-accounts` exposes general graph and RAG tools (`cypher_query`, `hybrid_search`, `corpus_*`). For memory-only policies and remote HTTPS `/oauth/mcp` + `zeta4g-auth` provisioning, follow the [Remote Personal OAuth and Memory MCP Wiki](https://github.com/zeta4lab/homebrew-tap/wiki/Remote-Personal-OAuth-and-Memory-MCP); for Codex and Claude Code Pantry setups, see Part 4 and the [Zeta4G Pantry Plugins Wiki](https://github.com/zeta4lab/zeta4g-plugins/wiki).

## Upgrading an existing installation

Before switching from the test home to an existing service, compare `ZETA4G_HOME` with the directory used by the service manager. Do not repeat initialization in a populated home. Homebrew does not schedule backups for you.

1. Block external requests and drain writes. While Base is running, make an encrypted backup and a logical snapshot. Protect the registration, keys, settings and a consistent copy of the authorization database. A logical snapshot can include secret values stored in personal memory.
2. Stop the managed services and run `brew update && brew upgrade zeta4lab/tap/zeta4g`. Check v2 registration with `z4g setup --status`. Verify that all five executables report 1.11.0. Start Base first.
3. For existing 2.x agent memory installations, follow the [memory guide](https://github.com/zeta4lab/homebrew-tap/wiki/Remote-Personal-OAuth-and-Memory-MCP). Register the new `zeta4g-mcp --memory-schema` output in the same database and run `zeta4g-mcp --memory-init`. A graph-only installation can skip this step.
4. Start MCP and then the authorization service. Check existing reads and writes, and verify that revoked connections still fail before reopening traffic. Work uploads require a separate grant.

To return to 1.10.0, pause external access and stop MCP and the authorization service. Roll back the authorization service first. Remove `records` if present. Return Base to 1.10.0, register ontology 2.1.0 and initialize it before starting the previous MCP. Preserve revocations and any new writes after reopening. For archives containing work steps, use Zeta4G 1.11.0 or later with support for ontology 2.2.0.

For hardware replacement or a lost `install.pk8`, transfer registration on the new machine with `z4g setup --transfer` (30-day cooldown applies). Complete backup, JSON snapshot migration (`z4g admin export`/`import`), and durable audit verification (`z4g admin audit verify`) procedures are documented in the [Backup, Restore, Upgrade, and Troubleshooting Wiki](https://github.com/zeta4lab/homebrew-tap/wiki/Backup-Restore-Upgrade-and-Troubleshooting).

## Understanding Registered Use License 1.3, Billing, and Privacy

The [Zeta4G Base Edition guide](https://license.zeta4.net/base/en/), [Installation and Licensing Wiki](https://github.com/zeta4lab/homebrew-tap/wiki/Installation-and-Licensing), and [Registered Use License 1.3](https://github.com/zeta4lab/homebrew-tap/blob/main/licenses/Registered-Use-1.3.txt) define the commercial and privacy boundaries:

| Topic | Official Terms Summary |
|---|---|
| Free trial | **365 days per registered device** from Polar verification; no credit card required and zero charge if you do not subscribe |
| Optional subscription | **US$5 or ₩7,000 per device per month** in the currency chosen at enrollment (applicable taxes shown in Polar) |
| Renewal, expiry & recovery | Running server automatically refreshes its signed v2 lease (valid up to 7 days + up to 3 days offline grace). Resuming within **14 days** after trial expiry starts billing immediately; when expired, **recovery mode** still permits reading, backing up, and exporting data |
| Permitted deployment | Personal or internal organizational use on devices and **self-controlled remote or cloud infrastructure** |
| Third-party service restriction | Providing Zeta4G or its functionality to third parties as **SaaS, hosting, a managed service, or a cloud service** (free or paid, including via APIs or plugins) requires separate written permission |
| Telemetry & privacy | No database contents, queries, documents, or ongoing usage telemetry are transmitted for licensing or billing; signed leases verify offline |
| Open-source components | Homebrew tap definitions (`zeta4lab/homebrew-tap`, excluding name/logo) and Rust Bolt driver (`zeta4lab/zeta4g-driver` `0.2.0`) use Apache-2.0 (`zeta4lab/zeta4g-tools` is an archived `0.30.0` snapshot under Apache-2.0) |

Polar Software, Inc. manages billing and cancellation through [My License](https://license.zeta4.net/account/en/). Reinstalling, changing email, or renewing a signed lease never restarts the 365-day trial.

## Notes on Data

- See the [official installation guide](https://license.zeta4.net/base/en/) and the [Homebrew wiki](https://github.com/zeta4lab/homebrew-tap/wiki) for setup and usage terms.
- Server `v1.0.1` and newer releases use `Registered Use License 1.3`, while `v1.0.0` retains `Registered Use License 1.2`.
- Production TLS certificate issuance, CRL distribution, key generation, and firewalling must follow your organization's own security policies.

## Update Log

- 2026-12-26: Cross-checked all commands against Base `v1.6.0` and the official wiki; added dedicated test-home safety warnings, the `local-test`-to-`production` constraint, `z4g auth` vs `z4g memory` vs `z4g setup` distinctions, verified `zeta4g-index` and `z4g search` options, upgrade/backup summaries, and Base and Pantry wiki links.
- 2027-01-01 · Updated installation, memory service upgrades and rollback for Base v1.11.0.

## Sources

- [Zeta4G Base v1.11.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.11.0)
- [Zeta4G Homebrew Tap Wiki](https://github.com/zeta4lab/homebrew-tap/wiki)
- [Installation and Licensing — Base Wiki](https://github.com/zeta4lab/homebrew-tap/wiki/Installation-and-Licensing)
- [Local Quickstart and Graph Queries — Base Wiki](https://github.com/zeta4lab/homebrew-tap/wiki/Local-Quickstart-and-Graph-Queries)
- [CLI Graph, Ontology, Search, and Index — Base Wiki](https://github.com/zeta4lab/homebrew-tap/wiki/CLI-Graph-Ontology-Search-and-Index)
- [Remote Personal OAuth and Memory MCP — Base Wiki](https://github.com/zeta4lab/homebrew-tap/wiki/Remote-Personal-OAuth-and-Memory-MCP)
- [Backup, Restore, Upgrade, and Troubleshooting — Base Wiki](https://github.com/zeta4lab/homebrew-tap/wiki/Backup-Restore-Upgrade-and-Troubleshooting)
- [Zeta4G Pantry Plugins Wiki](https://github.com/zeta4lab/zeta4g-plugins/wiki)
- [Zeta4G Base v1.6.0 Release Notes](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.6.0)
- [Homebrew Formula (`Formula/zeta4g.rb`)](https://github.com/zeta4lab/homebrew-tap/blob/main/Formula/zeta4g.rb)
- [Zeta4G Base Edition Installation & Subscription Guide](https://license.zeta4.net/base/en/)
- [Zeta4G Registered Use License 1.3](https://github.com/zeta4lab/homebrew-tap/blob/main/licenses/Registered-Use-1.3.txt)
- [Zeta4G Server License Terms](https://license.zeta4.net/terms)
- [Zeta4G Registration Privacy Notice](https://license.zeta4.net/privacy)
- [zeta4g-driver 0.2.0 — crates.io](https://crates.io/crates/zeta4g-driver/0.2.0)

---

This article was drafted with AI from public sources and reviewed by the editor before publication. Please verify the linked primary sources before making important decisions.
