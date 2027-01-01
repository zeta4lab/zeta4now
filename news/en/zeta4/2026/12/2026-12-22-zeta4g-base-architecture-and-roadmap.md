---
title: "How Zeta4G Base v1.11.0 keeps graph, full-text and vector reads in sync"
slug: 2026-12-22-zeta4g-base-architecture-and-roadmap
topic: zeta4
lang: en
published_at: 2026-12-22T09:05:00+09:00
updated_at: 2027-01-01T17:32:53+09:00
summary: "When can a search see a document edited in the same transaction? We trace read visibility and timeouts, measure the five v1.11.0 downloads and examine the changes in memory ontology 2.2.0."
tags:
  - Zeta4G
  - architecture
  - GraphRAG
  - OpenCypher
  - HNSW
  - BM25
  - MCP
  - Bolt
generated_by: codex
model: gpt-6
series:
  slug: zeta4g-base-launch
  part: 2
  label: "Part 2 · Architecture & Roadmap"
  in_feed: false
---

# How Zeta4G Base v1.11.0 keeps graph, full-text and vector reads in sync

## Searching immediately after an edit

Suppose an application renames an indexed document and immediately searches for the new title in the same transaction. Since [Base v1.9.1](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.9.1), full-text and vector searches consider earlier edits before selecting matches. Other sessions see committed data. A temporary search index can return `GR-MEM-001` if the query cannot reserve enough memory.

A query that exceeds its deadline before commit rolls back pending writes. A commit already in progress may still finish. If the client misses a response, check the outcome before repeating the write.

Zeta4G Base `v1.11.0` brings those surfaces into a single-node Rust server (`zeta4gd`). As documented in the [Zeta4G Homebrew Tap Wiki](https://github.com/zeta4lab/homebrew-tap/wiki), `zeta4gd` combines a property graph, OpenCypher over HTTP (`9044`) and Bolt (`9045`), gRPC administration (`9046`), shared and per-database ontology management, and **canonical derived BM25 full-text and HNSW vector indexes queried under a single MVCC snapshot**. Results remain consistent even while sources are updated or deleted, and external caches can track incremental changes per database and index name by comparing both `(generation, database_revision)`.

| Layer | Component | Primary Responsibility |
|---|---|---|
| Core database server | `zeta4gd` (Base `1.11.0`) | Property graph, single-MVCC-snapshot derived BM25 full-text & HNSW vector search, shared & per-DB ontologies, HTTP/HTTPS (`9044`), Bolt (`9045`), gRPC (`9046`) |
| Document indexing | `zeta4g-index` | File, directory, URL, Git (including `--allow-ssh`), and S3 ingestion, chunking, embeddings, `simple` RAG & `graphrag` extraction over gRPC |
| Agent & auth boundary | `zeta4g-mcp` and `zeta4g-auth` | Local stdio or remote HTTPS (`/oauth/mcp`) MCP bridge (general graph/RAG or memory-only mode) plus optional standalone OAuth authorization server (RFC 7662 introspection) |
| Unified client | `z4g` (via `homebrew-tap`) | Enrollment (`setup`), server lifecycle, Bolt Cypher `shell`, gRPC `admin`, DB `auth`, `ontology`, `search`, and remote `memory` CLI |

## Where ingestion and queries meet

A core design rule in Zeta4G Base is **strict boundary separation**. The database server (`zeta4gd`) never accepts LLM or embedding API keys, never reads source files directly, and never calls external model providers. Document ingestion, embedding, and GraphRAG extraction run externally inside `zeta4g-index` (which references API keys only by environment variable name via `credential_env` and supports API-key-free `local`/`local-hash` embeddings and `local-rules` extraction), streaming structured payloads into the server over gRPC (`9046`).

```mermaid
flowchart TB
  subgraph Sources["External Sources & Clients"]
    Docs["Local Docs, Git, URLs, S3"]
    App["Apps, Bolt Drivers, z4g CLI"]
    Agent["General MCP Clients\n(Codex, Claude Code, Antigravity, etc.)"]
  end

  subgraph Edge["Decoupled Boundary Tools (Bundled via Homebrew)"]
    Idx["zeta4g-index\nChunking, Embeddings, RAG/GraphRAG Extract"]
    Mcp["zeta4g-mcp\nMCP stdio / HTTPS Gateway"]
    Auth["zeta4g-auth (Optional)\nOAuth 2.0 Authorization Server"]
  end

  subgraph Core["zeta4gd Base 1.11.0 Single-Node Server"]
    Proto["HTTP/HTTPS 9044 · Bolt 9045 · gRPC 9046"]
    Graph["Property Graph & Shared/Per-DB Ontologies"]
    Search["Single-MVCC-Snapshot\nDerived BM25 Full-Text, HNSW Vectors & Chunks"]
  end

  Docs --> Idx
  Idx -->|"gRPC Ingest"| Proto
  App -->|"Bolt / HTTP / gRPC"| Proto
  Agent --> Mcp
  Auth -.->|"RFC 7662 Introspection"| Mcp
  Mcp -->|"HTTP / mTLS"| Proto
  Proto --> Graph
  Proto --> Search
```

Base v1.11.0 releases timestamps from completed read-only transactions. A transaction that creates a node and then deletes it leaves the node count unchanged, but it performed writes. The database retains that version history.

Readiness checks walk the node audit journal one record at a time and compare the head from the same snapshot. A concurrent append no longer makes a valid journal appear inconsistent.

- **Base `1.11.0` large-RAG limits** ([CLI, Ontology, Search, and Index Wiki](https://github.com/zeta4lab/homebrew-tap/wiki/CLI-Graph-Ontology-Search-and-Index)): A `simple` RAG session accepts up to **128 MiB** of encoded unique batches (staged to an anonymous temporary file inside the logical DB directory before publishing in one revision), while a `graphrag` session accepts up to **32 MiB**. Up to 2 concurrent ingest sessions are supported per service (256 MiB total Base RAG temp space), with up to 3 MiB per batch, 32,768 batches, 65,536 records per type, and 15-minute idle expiration.
- **Query and import safeguards (`v1.3.1`)**: `LOAD CSV` is disabled by default until `[import] directory` is configured in `core.toml` and `ingest.write` is granted. Standard queries exceeding `query.max_result_size` (100,000 rows default) now fail with `CY-EXEC-004` and roll back the entire transaction rather than silently truncating results (streamable read queries over HTTP `/query/stream` and Bolt remain uncapped).

## Download size on each platform

The original chart shows v1.3.0 at launch. The table below it compares the five downloaded archives with their sizes in the [signed v1.11.0 manifest](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.11.0).

![Horizontal stacked bar chart comparing the compressed archive sizes of Zeta4G Base v1.3.0's five native Rust binaries across macOS ARM64, Linux ARM64, and Linux x86_64](./2026-12-22-zeta4g-base-architecture-and-roadmap/v130-package-footprint-en.webp)

*Photo: Zeta4 Now (chart built from GitHub release-manifest.json) · Source: https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.0 · License: Zeta4 Now Original*

| v1.11.0 archive | macOS ARM64 | Linux ARM64 | Linux x86_64 |
| --- | ---: | ---: | ---: |
| `zeta4gd` | 12.94 MiB | 13.56 MiB | 14.71 MiB |
| `zeta4g-index` | 6.19 MiB | 7.12 MiB | 7.56 MiB |
| `z4g` | 4.58 MiB | 4.72 MiB | 5.06 MiB |
| `zeta4g-mcp` | 4.53 MiB | 4.69 MiB | 5.11 MiB |
| `zeta4g-auth` | 3.43 MiB | 3.59 MiB | 3.83 MiB |
| **Total** | 31.67 MiB | 33.68 MiB | 36.27 MiB |

Each figure divides bytes by 1,048,576 and rounds to two decimal places. Totals use the original byte counts. Installed disk space and runtime memory use are separate measurements.

## Bolt Driver Ecosystem and the Exact Scope of Rust `zeta4g-driver` 0.2.0

Because `zeta4gd` implements Bolt `4.4` and `5.0`–`5.4` (`HELLO`, `LOGON`, `LOGOFF`, `TELEMETRY`, `ROUTE`), standard Python (`neo4j`) and Node.js (`neo4j-driver`) drivers connect directly. For Rust applications, Zeta4Lab published the standalone Apache-2.0 driver [`zeta4lab/zeta4g-driver`](https://github.com/zeta4lab/zeta4g-driver) `v0.2.0` on [crates.io](https://crates.io/crates/zeta4g-driver/0.2.0) (`zeta4g-driver = "0.2"`, declared minimum Rust 1.85, tested with Rust 1.99.1 on Linux ARM64).

Version `0.2.0` resolves the `0.1.3` handshake rejection, negotiates Bolt `4.0`–`4.4` and `5.0`–`5.4` (including split `HELLO`/`LOGON` from 5.1 onward), enforces certificate and hostname verification for `bolt+s://` (with native or custom CA roots), and fixes connection-pool authentication and transaction lifecycle handling. Callers must specify port **`9045`** explicitly because omitting the port falls back to the legacy `7687` default.

Verification boundaries should be stated precisely: the `v0.2.0` release notes document **302 default tests plus 21 live integration tests passing against the official Linux ARM64 Base `1.5.0` release and its CLI**. That evidence is not a full Base `1.11.0` interoperability claim, nor does it claim other platforms, MSRV verification, cluster routing, or general Bolt 4.x/5.x conformance. Separately, the earlier [`zeta4lab/zeta4g-tools`](https://github.com/zeta4lab/zeta4g-tools) repository is now archived as a retired `0.30.0` historical snapshot under Apache-2.0; current supported `z4g` CLI binaries come from `zeta4lab/homebrew-tap`.

## Ways to connect to agent memory

As of January 1, 2027, only the single-node **`Base` edition** is publicly released through Homebrew (`zeta4lab/homebrew-tap`). The `HA` and `GX` cluster editions are not publicly released, and no public specifications, benchmarks, release timelines, or pricing are published for them in the tap or wiki.

Within the publicly released Base `1.11.0` stack, the [Remote Personal OAuth and Memory MCP Wiki](https://github.com/zeta4lab/homebrew-tap/wiki/Remote-Personal-OAuth-and-Memory-MCP) defines three supported memory deployment modes:

| Deployment Mode | Transport & Flags | Intended Audience & Rules |
|---|---|---|
| Local stdio bridge | `zeta4g-mcp --memory-policy <file>` or `--personal-memory <subject>` | Single trusted machine targeting local Base loopback; no inbound MCP port; uses mTLS upstream to `zeta4gd` in `production` |
| Remote personal OAuth | `zeta4g-mcp --memory-accounts <file>` (`/oauth/mcp`) + separate OAuth issuer (e.g., `zeta4g-auth`) | One owner across multiple devices and clients (Codex, Claude Code, `z4g memory`); isolated per owner `subject` (`personal: true`); explicit browser approval for folders, repos, and autosave |
| Separately configured shared / organizational | Multi-account bearer at `/mcp` (`credentials`) or shared OAuth entries in `connections.json` (optional `shared_groups`) | Distinct users with explicit operator-assigned project grants; never auto-grants access or auto-creates projects; personal accounts cannot join `shared_groups` |

## Per-database ontologies and work steps

Base supports both shared and **database-scoped ontologies**. This distinction was already documented in the [v1.6.0 feature series](https://github.com/zeta4lab/zeta4now/pull/257) and is separate from memory ontology 2.2.0 introduced with the work-record changes in v1.11.0. Operators can pass `--database <name>` (or the HTTP `x-zeta4g-database` header) to create and evolve database-scoped ontologies that override any same-named shared ontology inside that database. For instance, creating a `catalog` ontology in both `sales` and `support` lets `sales` define `Product`, run `VALIDATE ONTOLOGY FOR :Product`, and preview changes with `evolve --dry-run` without affecting `support` (`z4g` and `zeta4gd` should be upgraded together when using `--database` scoping).

Alongside custom ontologies, Base ships a built-in `agent-memory` ontology supporting eight structured memory types—`decision`, `discovery`, `bugfix`, `constraint`, `preference`, `procedure`, `task`, and `episode`—which underpins the `Zeta4G Pantry` (`0.6.2`) workflow examined in Part 4.

Version 2.2.0 of the built-in `agent-memory` ontology represents each action as a `Step`. If the last order is 2, completion requires orders 0, 1 and 2. Step 2 may arrive first. A sender cannot complete a turn by redefining the end as 1 when step 0 is missing. Upgrading alone grants no new work-upload permission.

## Notes on Data

- Live integration evidence for `zeta4g-driver 0.2.0` (302 default tests plus 21 live integration tests) applies to official Linux ARM64 Base `1.5.0` and is not claimed as full Base `1.11.0` interoperability or multi-platform coverage.
- The `HA` and `GX` cluster editions are not publicly released; unverified internal storage-engine implementation details and unpublished cluster specifications have been omitted.
- The Zeta4G server engine source code is proprietary, whereas the Homebrew tap definitions (`zeta4lab/homebrew-tap`), Rust Bolt driver (`zeta4lab/zeta4g-driver`), and archived `0.30.0` snapshot (`zeta4lab/zeta4g-tools`) use Apache-2.0.

## Update Log

- 2026-12-26: Updated architecture, per-database ontologies, Base large-RAG limits, `v1.6.0` archive size table, `zeta4g-driver 0.2.0` (Base `1.5.0` evidence boundary), `zeta4g-tools` archival status, and Base-only public scope from Base `v1.6.0` public releases and official wikis.
- 2027-01-01 · Updated search, audit checks, signed v1.11.0 archive sizes and memory ontology 2.2.0.

## Sources

- [Zeta4G Base v1.11.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.11.0)
- [Zeta4G Base v1.10.0](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.10.0)
- [Zeta4G Base v1.9.1](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.9.1)
- [Zeta4G Homebrew Tap Wiki](https://github.com/zeta4lab/homebrew-tap/wiki)
- [CLI Graph, Ontology, Search, and Index — Base Wiki](https://github.com/zeta4lab/homebrew-tap/wiki/CLI-Graph-Ontology-Search-and-Index)
- [Remote Personal OAuth and Memory MCP — Base Wiki](https://github.com/zeta4lab/homebrew-tap/wiki/Remote-Personal-OAuth-and-Memory-MCP)
- [Zeta4G Pantry Plugins Wiki](https://github.com/zeta4lab/zeta4g-plugins/wiki)
- [Zeta4G Base v1.6.0 Release and `release-manifest.json`](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.6.0)
- [Zeta4G Base v1.3.1 Release Notes](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.1)
- [Zeta4G Base v1.3.0 Release (Initial Package Footprint Baseline)](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.0)
- [Zeta4G Driver v0.2.0 Release Notes (`zeta4lab/zeta4g-driver`)](https://github.com/zeta4lab/zeta4g-driver/releases/tag/v0.2.0)
- [zeta4g-driver 0.2.0 — crates.io](https://crates.io/crates/zeta4g-driver/0.2.0)
- [zeta4lab/homebrew-tap README and Formula](https://github.com/zeta4lab/homebrew-tap)
- [zeta4lab/zeta4g-tools — Archived 0.30.0 Historical Snapshot](https://github.com/zeta4lab/zeta4g-tools)
- [Zeta4Lab Official Website](https://zeta4.net)

---

This article was drafted with AI from public sources and reviewed by the editor before publication. Please verify the linked primary sources before making important decisions.
