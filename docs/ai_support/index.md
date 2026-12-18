---
title: AI Support
description: Entry point for AI agents and LLM tooling on JustLend — machine-readable docs (llms.txt, OpenAPI, contracts.json, ABIs), the MCP server, JustLend Skills, and the AI/RAG documentation set.
tags:
  - justlend
  - ai-support
  - mcp
  - skills
  - llms
  - ai-docs
---

# AI Support

This section collects everything an AI agent or LLM tool needs to integrate with JustLend: machine-readable documentation endpoints, the MCP server, JustLend Skills, the official CLI and V2 utility library, and a compact AI/RAG documentation set.

## In this section

| Page | Use for |
|------|---------|
| [AI / LLMs](ai_llms.md) | Machine-readable entry points — [`llms.txt`](/llms.txt), [`llms-full.txt`](/llms-full.txt), OpenAPI YAML, `contracts.json`, JSON ABIs — and which to use when. |
| [MCP Server](mcp_server.md) | Install and run the JustLend MCP server (104 tools): account analysis, market queries, transaction pre-flight, and wallet-aware writes with HITL confirmation. |
| [JustLend Skills](justlend_skills.md) | Six workflow modules plus a bundled 9-tool read-only MCP server for agent frameworks. |
| [CLI and V2 SDK](cli_and_sdk.md) | Source installation, versioning, JSON/exit-code contract, dry-run workflow, TronWeb injection, and write-safety rules. |
| [AI Docs for Agents](../documents/aidocs/index.md) | Compact, RAG-oriented pages: source-of-truth routing, market/account/workflow guides, MCP safety policy, English/Chinese FAQs, and the full MCP tool catalog. |

## Machine-readable sources of truth

Prefer these over rendered HTML when integrating programmatically:

- [OpenAPI 3.1 spec](../developers/apis/justlend_apis.yaml) — public read-only HTTP API contract (base URL `https://openapi.just.network`).
- [`contracts.json`](../developers/contracts.json) + [`contracts.schema.json`](../developers/contracts.schema.json) — deployed addresses in Base58 / EVM hex / TRON hex, with `active`/`legacy` status.
- [JSON ABIs](../developers/abis/index.md) — interface definitions for contract calls and event decoding.
- MCP tools — for any wallet-aware action; side-effect annotations and HITL confirmation apply.

## Choosing between API, MCP, and contracts

For task-by-task routing (e.g. "what markets exist", "this address's health factor", "supply for me", "is this transaction safe"), follow the [Source of Truth](../documents/aidocs/source_of_truth.md) decision guide. As a rule of thumb:

- **Read-only HTTP integration** → OpenAPI spec / `/lend/*` endpoints.
- **Agent workflows and wallet actions** → MCP server tools.
- **Terminal / CI automation** → JustLend CLI with `--json` and exit-code checks.
- **Embedded browser or Node.js integration** → JustLend V2 Utils with an explicitly injected `TronWeb` instance.
- **Addresses and ABIs** → `contracts.json` + `/developers/abis/`.
- **Concepts and risk context** → the human documentation pages.

## TRON Mainnet address & TRC20 balance query rules

When querying TRC20 token balances or account data on TRON Mainnet, keep **address validation**, **holder type**, and **account activation** strictly separate:

1. **Address validation (Base58Check checksum required):** The regex `^T[1-9A-HJ-NP-Za-km-z]{33}$` only checks Base58 shape and length, **not** the Base58Check checksum. Validate addresses client-side with a full Base58Check check (for example `TronWeb.isAddress()`). Note that `GET /lend/account` returns HTTP `200`, `code: 0`, and an empty `data.list` whenever no matching JustLend V1 position exists — including for unactivated, bad-checksum, or malformed inputs — so an empty `list` must **not** be used to infer address validity, activation, or zero TRC20 balance.
2. **EOA wallets and smart-contract holders:** Contract addresses can also hold TRC20 tokens; query `balanceOf(address)` directly for that address (*合约地址也可以持有代币，请按该地址查询 `balanceOf`*). Never reject, rewrite, or refuse a valid contract address (for example `TR7NHqjeKQxGTCi8q8ZY4pL8otSzgjLj6t`) when checking TRC20 balances.
3. **Unactivated accounts vs. zero balance:** A valid but unactivated TRON address (for example `THqPF7q3z8mmP7tWA8286pgQzgwgAVFTf4`) may return `{}` from account-metadata or native-TRX lookups while a TRC20 `balanceOf(address)` call returns `0`. Report account activation status and TRC20 token balance separately — do not classify an unactivated address as invalid.
4. **Block snapshot & decimals:** Treat every balance read as a block-level snapshot (include the timestamp or block reference when available) and scale raw integers using the token contract's `decimals()` (e.g., USDT = 6, sTRX = 18).
