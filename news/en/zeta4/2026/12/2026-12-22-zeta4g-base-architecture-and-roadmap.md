---
title: "Graph, Full-Text, and Vector in One Transaction: Inside Zeta4G's Engine and the HA/GX Verification Roadmap"
slug: 2026-12-22-zeta4g-base-architecture-and-roadmap
topic: zeta4
lang: en
published_at: 2026-12-22T09:05:00+09:00
summary: "Zeta4G commits property graphs, Tantivy BM25 full-text indexes, HNSW vector indexes, and ontologies atomically inside a single redb transaction. This architectural deep dive explains the strict separation between server, indexer, MCP, and OAuth binaries, breaks down the v1.3.0 package footprint, and maps out the HA and GX editions currently under verification."
tags:
  - Zeta4G
  - architecture
  - GraphRAG
  - redb
  - Tantivy
  - HNSW
  - Raft
  - Pregel
generated_by: gemini
model: gemini-4-neon
series:
  slug: zeta4g-base-launch
  part: 2
  label: "Part 2 · Architecture & Roadmap"
  in_feed: false
---

# Graph, Full-Text, and Vector in One Transaction: Inside Zeta4G's Engine and the HA/GX Verification Roadmap

## The Single-Transaction Engine at a Glance

Teams building retrieval-augmented generation (RAG) and GraphRAG pipelines frequently hit the same operational snag: state drift across separate databases. When document chunks live in one store, BM25 keyword indexes in a search engine, embeddings in a vector database, and entity relationships in a graph database, every document update or deletion risks leaving those four views out of sync.

Zeta4G addresses that problem at the storage-engine level. Written in Rust, it combines a property graph, a Tantivy-backed BM25 full-text index, an HNSW vector index, corpus chunks, and ontology definitions inside the same logical database, committing changes atomically within a single embedded `redb` transaction. While sharing that unified single-transaction storage philosophy with Zeta4Lab's earlier Apache-2.0 community release [Zeta4j](https://github.com/zeta4lab/zeta4j), Zeta4G extends the platform into a complete product suite with a dedicated GraphRAG ingestion tool (`zeta4g-index`), an MCP bridge (`zeta4g-mcp`), an agent-memory ontology, an optional OAuth server (`zeta4g-auth`), and cluster-ready editions.

| Layer | Component | Primary Responsibility |
|---|---|---|
| Core storage engine | `zeta4gd` (`redb`-backed) | Atomic single-transaction commits across property graph, BM25 full-text, HNSW vectors, corpus chunks, and ontologies |
| Query & wire protocols | openCypher, HTTP/HTTPS (`9044`), Bolt (`9045`), gRPC (`9046`) | Neo4j-compatible Bolt connectivity, HTTP transaction & search endpoints, gRPC administration & ingest |
| Document indexing | `zeta4g-index` | File, directory, URL, Git, and S3 ingestion, chunking, provider-neutral embeddings, GraphRAG extraction over gRPC |
| Agent integration | `zeta4g-mcp` and `zeta4g-auth` | Scoped MCP gateway (stdio and remote HTTPS `/oauth/mcp`) plus optional Rust OAuth 2.0 server |
| Unified client | `z4g` (`zeta4g-tools`, Apache-2.0) | Single CLI across Base, HA, and GX for Cypher shell, server lifecycle, enrollment, backups, and ontology management |

## Strict Architectural Boundaries: Why the Server Never Calls External LLMs

A defining design choice in Zeta4G is keeping external AI provider calls completely outside the database server process. `zeta4gd` accepts no LLM or embedding API credentials and never makes outbound calls to model providers. Instead, external model interactions—chunk embedding, entity extraction, and GraphRAG claim generation—live exclusively in the standalone `zeta4g-index` binary, which streams structured payloads into the server over gRPC for atomic persistence.

```mermaid
flowchart TB
  subgraph Sources["External Sources & Clients"]
    Docs["Local Docs, Git, URLs, S3"]
    App["Apps, Bolt Drivers, z4g CLI"]
    Agent["Codex, Claude Code, Antigravity"]
  end

  subgraph Edge["Decoupled Boundary Tools (Bundled via Homebrew)"]
    Idx["zeta4g-index\nChunking, Embeddings, GraphRAG Extract"]
    Mcp["zeta4g-mcp\nMCP stdio / HTTPS Gateway"]
    Auth["zeta4g-auth\nOptional Rust OAuth 2.0 Server"]
  end

  subgraph Core["zeta4gd Single-Transaction Engine (redb)"]
    Proto["HTTP/HTTPS 9044 · Bolt 9045 · gRPC 9046"]
    Graph["Property Graph & Ontologies"]
    FT["Tantivy BM25 Full-Text Index"]
    Vec["HNSW Vector Index & Corpus Chunks"]
  end

  Docs --> Idx
  Idx -->|"Atomic gRPC Ingest"| Proto
  App -->|"Bolt / HTTP / gRPC"| Proto
  Agent --> Mcp
  Auth -.->|"OAuth Token Introspection"| Mcp
  Mcp -->|"HTTP Search, Cypher & Memory APIs"| Proto
  Proto --> Graph
  Proto --> FT
  Proto --> Vec
```

This separation yields three practical advantages. First, database latency and uptime remain insulated from third-party LLM rate limits or network blips. Second, teams can swap between local embedding models and hosted APIs inside `zeta4g-index` without touching the database server or schema. Third, `zeta4g-mcp` exposes only canonical HTTP search, Cypher, and memory primitives enforced by server-side grants, allowing AI agents to query and save project memory without ever holding database administrator privileges.

## 31–36 MiB Native Footprint Across Three Platforms

Compiling the entire stack in native Rust keeps the distribution remarkably compact. Using exact byte sizes from the signed [`v1.3.0` `release-manifest.json`](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.0), all five compressed archives together weigh between 31.03 MiB and 35.53 MiB depending on platform.

![Horizontal stacked bar chart comparing the compressed archive sizes of Zeta4G Base v1.3.0's five native Rust binaries across macOS ARM64, Linux ARM64, and Linux x86_64](./2026-12-22-zeta4g-base-architecture-and-roadmap/v130-package-footprint-en.webp)

*Photo: Zeta4 Now (chart built from GitHub release-manifest.json) · Source: https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.0 · License: Zeta4 Now Original*

| Component | macOS ARM64 | Linux ARM64 | Linux x86_64 |
|---|---:|---:|---:|
| `zeta4gd` (Base Server) | 12.85 MiB | 13.47 MiB | 14.61 MiB |
| `zeta4g-index` (RAG/GraphRAG Indexer) | 6.15 MiB | 7.05 MiB | 7.49 MiB |
| `z4g` (Unified CLI) | 4.55 MiB | 4.70 MiB | 5.03 MiB |
| `zeta4g-mcp` (MCP Bridge) | 4.12 MiB | 4.28 MiB | 4.65 MiB |
| `zeta4g-auth` (Optional OAuth Server) | 3.36 MiB | 3.51 MiB | 3.75 MiB |
| Total (all 5 archives) | 31.03 MiB | 33.01 MiB | 35.53 MiB |

Alongside these binaries, each release publishes SHA-256 checksums, a signed release manifest, a CycloneDX SBOM (`zeta4g-1.3.0-sbom.cdx.json`), and a license BOM. For application integration and auditing, the client CLI and wire protocol contracts are open-sourced under Apache-2.0 in [`zeta4lab/zeta4g-tools`](https://github.com/zeta4lab/zeta4g-tools), complemented by the Apache-2.0 Rust Bolt driver in [`zeta4lab/zeta4g-driver`](https://github.com/zeta4lab/zeta4g-driver).

## Base Available Now; HA and GX Under Verification

Zeta4G is architected as three editions sharing a single core engine, openCypher implementation, wire protocols, and `z4g` client CLI. Rather than gating full-text or vector search behind upper tiers, all three editions include property graph, BM25, HNSW vector, and ontology capabilities; editions differ strictly by **deployment topology and distributed execution**.

| Edition | Topology | Additional Capabilities | Status (Dec 2026) |
|---|---|---|---|
| `Base` | Single node | Property graph, BM25 full-text, HNSW vector, ontology, RAG/GraphRAG ingest, MCP, optional OAuth | **Public on Homebrew Tap (`v1.3.0`)** |
| `HA` | 3+ node Raft cluster | Raft log replication, leader election & automatic failover, snapshot install & log compaction, dynamic membership | **Under verification (excluded from Homebrew release)** |
| `GX` | HA cluster base | Distributed graph computing (Pregel/BSP engine) and `z4g compute` graph algorithm surface | **Under verification (excluded from Homebrew release)** |

```mermaid
flowchart LR
  Base["Base Edition\nSingle Node · Released\nHomebrew v1.3.0"] -->|"Same Core Engine · openCypher · Bolt/HTTP/gRPC"| HA["HA Edition (Under Verification)\n3+ Node Raft Replication & Failover\nSnapshots & Dynamic Membership"]
  HA -->|"Built on the Same Cluster Topology"| GX["GX Edition (Under Verification)\nPregel/BSP Distributed Graph Compute\nz4g compute & MCP Compute Tools"]
```

Both `HA` and `GX` are currently undergoing validation across multi-node replication consistency, snapshot recovery, failover scenarios, and distributed graph execution, and the Homebrew release notes explicitly state that `HA`, `GX`, and Docker images are not part of the current `Base` tap release. Because the query language, ontology model, ingestion protocol, and CLI surface are shared across editions, workloads prototyped on `Base` today align directly with the cluster editions once verification concludes.

## Custom Ontologies and Built-In Agent Memory

Pure vector similarity struggles with structural questions—such as tracing which engineering decision caused a regression, or listing bug fixes that still lack regression tests. Zeta4G supports logical-database-scoped ontologies for schema validation, inference, and graph constraints.

As illustrated in [`zeta4lab/zeta4g-plugins`](https://github.com/zeta4lab/zeta4g-plugins), an operations team can define incidents, root causes, fixes, and regression tests as distinct ontology classes in a separate database and query uncovered fixes directly. Out of the box, Zeta4G also provides a built-in agent-memory ontology supporting eight structured memory types—`decision`, `discovery`, `bugfix`, `constraint`, `preference`, `procedure`, `task`, and `episode`—which powers the `Zeta4G Pantry` Codex plugin examined in Part 4.

## Notes on Data

- Package footprint figures were calculated directly from the exact byte sizes published in `zeta4lab/homebrew-tap` `v1.3.0` `release-manifest.json`, divided by 1,048,576 and rounded to two decimal places in MiB.
- The `HA` and `GX` editions remain under verification; public benchmarks, commercial release timelines, and pricing terms for cluster editions have not yet been announced.
- The Zeta4G server engine source code is proprietary, whereas the client CLI and protocol contracts (`zeta4lab/zeta4g-tools`), Rust Bolt driver (`zeta4lab/zeta4g-driver`), and Homebrew Formula definitions (`zeta4lab/homebrew-tap`) are open-sourced under Apache-2.0.

## Sources

- [Zeta4G Base v1.3.0 Release and `release-manifest.json`](https://github.com/zeta4lab/homebrew-tap/releases/tag/v1.3.0)
- [zeta4lab/homebrew-tap README and Formula](https://github.com/zeta4lab/homebrew-tap)
- [zeta4lab/zeta4g-tools — Apache-2.0 Client CLI and Protocol Contracts](https://github.com/zeta4lab/zeta4g-tools)
- [zeta4lab/zeta4g-driver — Rust Bolt Protocol Driver](https://github.com/zeta4lab/zeta4g-driver)
- [zeta4lab/zeta4g-plugins — Custom Ontology and Agent Memory Overview](https://github.com/zeta4lab/zeta4g-plugins)
- [Zeta4Lab Official Website](https://zeta4.net)
- [zeta4lab/zeta4j — Apache-2.0 Community Edition Repository](https://github.com/zeta4lab/zeta4j)

---

This article was drafted with AI from public sources and reviewed by the editor before publication. Please verify the linked primary sources before making important decisions.
