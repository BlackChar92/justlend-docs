---
title: JustLend Skills
description: "GitHub-distributed JustLend Skills — 6 workflow modules plus a bundled 9-tool read-only MCP server for AI agents. CLI also available."
---

# JustLend Skills

**GitHub**: [https://github.com/justlend/justlend-skills](https://github.com/justlend/justlend-skills)

JustLend Skills is a GitHub-distributed AI Agent skills project for the **JustLend** protocol on TRON. Its local package identifier is `@justlend/justlend-skills`. It provides structured skill instructions and a lightweight **read-only** [MCP server](https://modelcontextprotocol.io/) (9 query tools) that enables AI agents (Claude Code, Claude Desktop, Cursor, Codex, etc.) to query market data, monitor account positions, and analyze DeFi lending information.

**Current version:** `1.1.1` · bundled MCP output schema: `1.0.0`

!!! important "Install from GitHub, not the npm registry"
    `@justlend/justlend-skills` is **not currently published to npm**. The scoped name identifies the cloned project for local tooling; it is not an installable registry package. Clone the [GitHub repository](https://github.com/justlend/justlend-skills) and run `bash install.sh`. Do **not** run `npm install @justlend/justlend-skills`.

It also works as a standalone **CLI tool** for quick market checks directly from the terminal.

!!! note
    The bundled MCP server and standalone CLI are **read-only** and never sign transactions. The package's workflow skill files also cover writes such as lending, staking, energy rental/direct purchase, and governance; those actions route to the full MCP server: [@justlend/mcp-server-justlend](mcp_server.md), require a signing wallet, and require explicit confirmation.

!!! note "Bundled server is read-only V1; V2 (Moolah) needs the full server"
    The **bundled lite MCP server** (the 9 query tools) is **read-only JustLend V1** (the Compound V2-style pooled markets). The package also ships workflow modules whose execution is not part of the lite server — `justlend-lending-v2`, `justlend-trx-staking`, `justlend-energy-rental`, `justlend-energy-purchase`, and `justlend-governance-v1` require the [full MCP server](mcp_server.md). To *query* V2 (Moolah) read-only (vault APY/TVL, market parameters, user positions, liquidation candidates), use the full server's read-only `get_moolah_*` tools — e.g. `get_moolah_vaults`, `get_moolah_markets`, `get_moolah_user_position`, `get_moolah_dashboard` — documented in [MCP Server → JustLend V2 (Moolah)](mcp_server.md). Those read tools require no wallet; only the V2 *write* tools do.

!!! tip "Companion references for agents using these tools"
    The tool outputs use protocol-specific terminology — `mantissa`, `borrowIndex`, `exchangeRate`, `collateralFactor`, `closeFactor`, `liquidationIncentive`, `status: active|legacy`. Each is defined in the [Glossary](../resources/glossary.md) with units and on-chain encoding. When asking the agent to *act* on a market (e.g. supply, repay), point it at [Common Pitfalls](../developers/common_pitfalls.md) first — the same gotchas (USDT `approve()` race, decimals mismatch, etc.) apply whether the agent uses Skills, the full MCP server, or raw TronWeb.

## Overview

[JustLend](https://justlend.org) is the largest lending protocol on TRON, based on the Compound V2 architecture. JustLend Skills wraps the core query functionality into MCP tools and structured skill instructions that AI agents can use.

### Key Capabilities

- **Market Data**: Real-time APYs (including mining rewards), TVL, utilization rates for all markets
- **Protocol Dashboard**: Total supply, borrow volume, TVL, and user count across the protocol
- **Account Analysis**: On-chain Comptroller liquidity/shortfall liquidation risk checks, API position data, and balance queries
- **Token Balances**: Query native TRX and TRC20 token balances (USDT, USDD, USDC, BTC, ETH, SUN, WIN, etc.)
- **Token Allowances**: Check TRC20 approval status for JustLend contracts

### Skill Modules

The project includes 6 structured skill modules in the `/skills` directory that provide AI agents with domain-specific instructions and workflows:

| Skill | Description | MCP Server Required | Read-only boundary & Full MCP handoff | Wallet & HITL confirmation |
|-------|-------------|---------------------|---------------------------------------|----------------------------|
| **justlend-lending-v1** | V1 lending queries and supply/borrow/repay/withdraw workflows | Built-in for reads; Full MCP for writes | Bundled 9-tool server handles read-only market, position, balance, and allowance checks; hand off to Full MCP Server when initiating `approve_underlying`, `supply`, `borrow`, `repay`, or `withdraw`. | Reads: API key only (no wallet, no HITL). Writes: signing wallet + explicit HITL confirmation. |
| **justlend-lending-v2** | JustLend V2 (Moolah) isolated markets + ERC4626 vaults: supply/borrow/liquidate | Full MCP Server | Not in bundled lite server — hand off to Full MCP Server for V2 reads (`get_moolah_*`) and writes (market: `moolah_supply_collateral` / `moolah_borrow` / `moolah_repay` / `moolah_withdraw_collateral` (`approve_moolah_proxy` only for TRC20 collateral supply or repayment); vault: `moolah_vault_deposit` / `moolah_vault_withdraw` / `moolah_vault_redeem` (`approve_moolah_vault` only for TRC20 deposits); liquidation: `approve_liquidator_token` → `moolah_liquidate`). | Full MCP reads: no signing / no HITL (`get_moolah_user_position` needs no wallet with explicit `address`, or wallet context when omitted). Writes (especially irreversible `moolah_liquidate`): signing wallet + HITL. |
| **justlend-trx-staking** | Stake TRX for sTRX liquid staking tokens | Full MCP Server | Bundled lite server only checks native `get_trx_balance`; hand off to Full MCP Server for sTRX status reads (`get_strx_dashboard`, `get_strx_account`, `get_strx_balance`, `check_strx_withdrawal_eligibility`) and writes (`stake_trx_to_strx`, `unstake_strx`, `claim_strx_rewards`). | Public `get_strx_dashboard` & explicit-`address` status reads: no wallet / no HITL. Omitting `address` on account/balance/eligibility reads: configured wallet context (no signing) / no HITL. Writes (`unstake_strx`, etc.): signing wallet + unbonding disclosure + explicit HITL. |
| **justlend-energy-rental** | Rent TRON Energy at discounted rates (50-80% cheaper) | Full MCP Server | Hand off to Full MCP Server for quotes/order reads (`calculate_energy_rental_price`, `get_user_energy_rental_orders`, `get_energy_rent_info`, `get_return_rental_info`) and writes (`rent_energy`, `return_energy_rental`). | Reads: no signing / no HITL. Without `receiverAddress`, `calculate_energy_rental_price` gives a wallet-free estimate only; with `receiverAddress`, it requires a configured wallet context (no signing, no HITL) to check for renewals. Order/rent-info reads need wallet context only if `address`/`renterAddress` is omitted. Writes: signing wallet + `maxPrepaymentTrx` / `expectedIsRenewal` review + HITL. |
| **justlend-energy-purchase** | Quote, confirm, track, and safely inspect unresolved direct Energy purchases | Full MCP Server | Hand off to Full MCP Server for quote/history/risk reads and `buy_energy_direct` payment submission. | Reads: no signing / no HITL. Quotes need no wallet. `get_energy_purchase_history` needs wallet context only if `address` is omitted; `get_energy_payment_risk` always needs it. `buy_energy_direct`: signing wallet + exact `total_sun` HITL. |
| **justlend-governance-v1** | View proposals, deposit JST for voting power, cast votes | Full MCP Server | Hand off to Full MCP Server for proposal/vote reads (`get_proposal_list`, `get_vote_info`) and voting writes (`approve_jst_for_voting`, `deposit_jst_for_votes`, `cast_vote`, `withdraw_votes_*`). | Public reads & explicit-`address` `get_vote_info`: no wallet / no HITL; omitting `address` requires wallet context (no signing). Writes (locking JST as WJST / voting): signing wallet + explicit HITL. |

The read-only portions of `justlend-lending-v1` work with the built-in 9 query tools. Its write flows and the other five skills require the [full MCP server](mcp_server.md) for tool execution. Across all modules, read-only queries never require signing or HITL approval (note that Full MCP reads require a configured wallet context when an optional `address`/`renterAddress` parameter is omitted, when `calculate_energy_rental_price` checks renewals with `receiverAddress`, or for `get_energy_payment_risk`); crossing into any state-changing write tool requires handing off to `@justlend/mcp-server-justlend` with a signing wallet and explicit user confirmation.

## Bundled Market Shortcuts

!!! warning "Not an exhaustive market list"
    The table below lists the **8 static shortcuts** used by the bundled `get_token_balance` and `check_allowance` implementations. It is **not** the protocol's full market roster. The JustLend protocol exposes **18 active + 6 legacy = 24 markets total**, including active `jU`. `get_all_markets` queries the visible live inventory; `get_supported_markets` returns only these 8 shortcuts. Use the full MCP server or `contracts.json` for the complete static address catalog.

**Single source of truth for the live market list (in order of preference):**

1. **Live API** — `GET https://openapi.just.network/lend/jtoken` returns the authoritative jToken list with addresses, APYs, and TVL.
2. **Machine-readable address book** — [`/developers/contracts.json`](../developers/contracts.json) (regenerated from the MCP server's `chains.ts`).
3. **Rendered table** — [APIs §2 — jToken Address Reference](../developers/apis.md#2-jtoken-address-reference) (all 24 markets, legacy rows tagged).

| Shortcut | jToken | Underlying | Status / purpose |
|----------|--------|------------|------------------|
| `TRX` | jTRX | TRX | Active; native balance, no allowance |
| `USDT` | jUSDT | USDT | Active shortcut |
| `USDD` | jUSDD | USDD | Active shortcut |
| `USDC` | jUSDCOLD | USDCOLD | Legacy compatibility shortcut |
| `BTC` | jBTC | BTC | Active shortcut |
| `ETH` | jETH | ETH | Active shortcut |
| `SUN` | jSUN | SUN | Active shortcut |
| `WIN` | jWIN | WIN | Active shortcut |

Markets currently **closed** to new supply/borrow (legacy, queryable but do not direct new deposits to them): `jUSDCOLD`, `jUSDDOLD`, `jUSDJ`, `jWBTT`, `jSUNOLD`, `jBUSDOLD`.

## Prerequisites

- [Node.js](https://nodejs.org/) **24.22.3** (recommended)
- [TronGrid API key](https://www.trongrid.io/) (required)

## Installation from GitHub

```bash
git clone https://github.com/justlend/justlend-skills.git
cd justlend-skills
bash install.sh
```

Or install the cloned repository's dependencies manually:

```bash
npm install
npm test               # offline MCP schema/version/error-contract checks
npm run test:smoke     # live 24-market inventory drift check
```

The `npm install` command above must be run **inside the cloned repository**; it does not install `@justlend/justlend-skills` from npm. The `install.sh` script installs those dependencies, creates `.env`, and prompts for your TronGrid API key.

## Configuration

Create a `.env` file in the `justlend-skills` install directory (or use `install.sh`). The server loads `<justlend-skills>/.env` relative to the script path regardless of your client's working directory; explicit client `env` entries override `.env`:

```env
# Required — get from https://www.trongrid.io/
TRONGRID_API_KEY=your_trongrid_api_key

# Network: mainnet (default) or nile (testnet)
# On nile, on-chain RPC tools work out of the box; REST API tools require JUSTLEND_API_HOST.
NETWORK=mainnet

# Optional custom JustLend REST API host (required on nile for REST-backed tools)
# JUSTLEND_API_HOST=
```

Setting `NETWORK=nile` routes RPC calls to `https://nile.trongrid.io` and swaps the Comptroller and all 8 shortcut contract addresses to Nile testnet deployments (`get_account_summary`, `get_trx_balance`, `get_token_balance`, `check_allowance`, `get_supported_markets` work out of the box on Nile). Because JustLend does not operate a public Nile REST API host, REST-backed tools (`get_all_markets`, `get_dashboard`, `get_jtoken_details`, `get_account_data_from_api`) fail fast with `invalid_input` on Nile unless `JUSTLEND_API_HOST` is explicitly set. Any `NETWORK` value other than `mainnet` or `nile` fails with `invalid_input`.

### Client Configuration

!!! tip "Resolving the install path"
    The MCP config snippets below use `/ABSOLUTE_PATH_TO/justlend-skills/...` as a placeholder. Replace it with the absolute path of the directory you cloned into. From inside the cloned repo, the absolute path to the server entry script is just:

    ```bash
    echo "$(pwd)/scripts/mcp_server.mjs"
    ```

    For a one-step install on macOS / Linux, the following command edits Claude Desktop's config in place using `jq` (after you have cloned the repo and `cd`-ed into it):

    ```bash
    JL_DIR="$(pwd)"
    CONFIG="$HOME/Library/Application Support/Claude/claude_desktop_config.json"
    mkdir -p "$(dirname "$CONFIG")"
    [ -f "$CONFIG" ] || echo '{"mcpServers":{}}' > "$CONFIG"
    jq --arg cmd node --arg arg "$JL_DIR/scripts/mcp_server.mjs" --arg key "${TRONGRID_API_KEY:?set TRONGRID_API_KEY first}" \
       '.mcpServers.justlend = {command:$cmd, args:[$arg], env:{TRONGRID_API_KEY:$key}}' \
       "$CONFIG" > "$CONFIG.tmp" && mv "$CONFIG.tmp" "$CONFIG"
    ```

#### Claude Desktop

Edit `~/Library/Application Support/Claude/claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "justlend": {
      "command": "node",
      "args": ["/ABSOLUTE_PATH_TO/justlend-skills/scripts/mcp_server.mjs"],
      "env": {
        "TRONGRID_API_KEY": "your_key"
      }
    }
  }
}
```

#### Cursor

Add to `.cursor/mcp.json` (do not commit a real API key if `.cursor/mcp.json` is tracked in Git — either store your key in git-ignored `justlend-skills/.env` and omit `env`, or keep the config untracked):

```json
{
  "mcpServers": {
    "justlend": {
      "command": "node",
      "args": ["/ABSOLUTE_PATH_TO/justlend-skills/scripts/mcp_server.mjs"]
    }
  }
}
```

#### Claude Code

For a **shared project-scoped** server, add to **`.mcp.json`** in your repository root using environment-variable expansion (`${TRONGRID_API_KEY}`) — or omit `env` so the server reads your git-ignored `justlend-skills/.env` (never write a literal API key into shared `.mcp.json`; `.claude/settings.local.json` is for permission/approval settings, not `mcpServers`):

```json
{
  "mcpServers": {
    "justlend": {
      "command": "node",
      "args": ["/ABSOLUTE_PATH_TO/justlend-skills/scripts/mcp_server.mjs"],
      "env": {
        "TRONGRID_API_KEY": "${TRONGRID_API_KEY}"
      }
    }
  }
}
```

Or register the server using the Claude Code CLI:

```bash
# Project scope (writes to shared .mcp.json — single quotes keep ${TRONGRID_API_KEY} unexpanded, never a literal secret)
claude mcp add --scope project justlend \
  -e 'TRONGRID_API_KEY=${TRONGRID_API_KEY}' \
  -- node /ABSOLUTE_PATH_TO/justlend-skills/scripts/mcp_server.mjs

# Or local/private scope (stored in ~/.claude.json, not committed to Git)
claude mcp add --scope local justlend \
  -e TRONGRID_API_KEY=your_key \
  -- node /ABSOLUTE_PATH_TO/justlend-skills/scripts/mcp_server.mjs
```

#### Codex CLI

```bash
git clone https://github.com/justlend/justlend-skills ~/.codex/justlend-skills
cd ~/.codex/justlend-skills && bash install.sh
mkdir -p ~/.agents/skills
ln -s ~/.codex/justlend-skills/skills ~/.agents/skills/justlend-skills
```

## Usage

### MCP Server Mode

For AI agent integrations (Claude Desktop, Cursor, Claude Code, etc.):

```bash
npm start
```

The server communicates over stdio and exposes 9 read-only MCP tools.

### CLI Tool Mode

For quick checks directly from the terminal:

```bash
node scripts/justlend_api.mjs markets              # List all markets with APY
node scripts/justlend_api.mjs dashboard            # Protocol dashboard (TVL, users)
node scripts/justlend_api.mjs supported-markets    # List 8 bundled shortcuts & addresses
node scripts/justlend_api.mjs balance <addr>       # Check TRX balance
node scripts/justlend_api.mjs balance <addr> USDT  # Check token balance
node scripts/justlend_api.mjs account <addr>       # Account health status
node scripts/justlend_api.mjs account-api <addr>   # Full account data from API
node scripts/justlend_api.mjs jtoken-details <jtoken>  # Detailed jToken info
node scripts/justlend_api.mjs allowance <addr> USDT    # Check TRC20 approval
```

## Skills Reference

### JustLend Lending (justlend-lending-v1)

Core lending skill providing market queries, account analysis, and health factor monitoring workflows.

**Workflow Rules:**

1. **Always check before advising** — use `get_all_markets` for APYs/TVL, `get_account_summary` for on-chain liquidity/shortfall/liquidation status (and `get_account_data_from_api` for detailed positions), and `get_trx_balance` / `get_token_balance` to verify balances
2. **TRC20 approval awareness** — use `check_allowance` to check approval status before recommending supply or repay operations
3. **Risk assessment** — call `get_account_summary` to evaluate liquidation risk (`liquidityUSD`, `shortfallUSD`, `isLiquidatable`, `status`); judge risk strictly by `isLiquidatable: true` / `status: "AT RISK"` rather than `shortfallUSD > 0` (small non-zero shortfalls under `$0.005` format as `"0.00"` while already `AT RISK`). If Comptroller returns a non-zero error code, the tool returns an error rather than `SAFE`

### sTRX Staking (justlend-trx-staking)

Liquid staking skill for TRX. Stake TRX to receive sTRX tokens that earn staking rewards automatically while remaining usable in DeFi.

!!! note "Read-only boundary, Full MCP handoff & HITL confirmation"
    This skill requires the [full MCP server](mcp_server.md) for tool execution (the bundled 9-tool lite server covers V1 market/balance queries only, not sTRX tools).

    - **Read-only status queries (no signing, no HITL):** `get_strx_dashboard` needs no wallet; `get_strx_account`, `get_strx_balance`, and `check_strx_withdrawal_eligibility` need no wallet when `address` is passed explicitly, or require a **configured wallet context** (still no signing, no HITL) when `address` is omitted. Reading status never authorizes a transaction.
    - **Write handoff (`stake_trx_to_strx`, `unstake_strx`, `claim_strx_rewards`):** Switching from viewing status to initiating `unstake_strx` (or staking/claiming) requires the full MCP server with a **signing wallet**, previewing current sTRX balance/exchange rate and the **~14-day unbonding period**, and obtaining **explicit user HITL confirmation** before signing.

**How it works:** Deposit TRX → receive sTRX → rewards accrue via exchange rate appreciation → unstake with ~14 day unbonding period.

### Energy Rental (justlend-energy-rental)

Rent TRON Energy from the JustLend marketplace at 50-80% lower cost than burning TRX for transaction fees. With `@justlend/mcp-server-justlend` `v1.1.4+`, preview with `calculate_energy_rental_price` passing `receiverAddress`, confirm order type (`expectedIsRenewal`), additive `durationHours` (never forwarding `totalDurationHours`), and `maxPrepaymentTrx`, then forward `rentEnergyParams` verbatim to `rent_energy`.

!!! note
    This skill requires the [full MCP server](mcp_server.md) for tool execution.

### Energy Direct Purchase (justlend-energy-purchase)

Obtain an authoritative quote, confirm the exact `total_sun` payment, submit it for backend-controlled broadcast, track token-bearing orders, recover tokenless results through public payer history, and inspect the configured wallet’s unresolved risk state before initiating another purchase.

!!! warning
    This skill requires the [full MCP server](mcp_server.md) and a signing wallet. Mainnet uses the official `https://tegrow.ablesdxd.link` endpoint by default; a custom/test or non-mainnet service must be configured explicitly. Never expose a private key or signed transaction in tool output. The full server may retain the exact signed request in a local mode-`0600` recovery file after an ambiguous submission. The no-argument risk check is read-only and never replays it; never retry with a second payment while payment risk is unresolved.

### DAO Governance (justlend-governance-v1)

Participate in JUST DAO governance proposals. Deposit JST for voting power (1 JST = 1 Vote), cast votes, and reclaim votes after proposals end.

!!! note
    This skill requires the [full MCP server](mcp_server.md) for tool execution.

**Voting Workflow:**

1. `get_proposal_list` — find active proposals
2. `get_vote_info` — check available voting power
3. If no votes: `approve_jst_for_voting` → `deposit_jst_for_votes`
4. `cast_vote` — vote FOR or AGAINST
5. After proposal ends: `withdraw_votes_from_proposal` → `withdraw_votes_to_jst`

## MCP Tools Reference

### Tools (9 total, all read-only)

Every tool declares both `inputSchema` and `outputSchema`. For backward compatibility, successful calls keep the raw result as JSON text in `content[0].text`; schema-aware clients should consume `structuredContent`:

```json
{
  "schemaVersion": "1.0.0",
  "tool": "get_all_markets",
  "result": []
}
```

Pin schema major `1`. Input types and required flags come from each tool's `inputSchema`; all current arguments are strings and unknown properties are rejected. The table below documents the **business `result` fields** inside the `structuredContent: { schemaVersion, tool, result }` MCP envelope:

| Tool | Input (· required) | Business `result` output (actual fields) |
|------|--------------------|------------------------------------------|
| `get_all_markets` | _(none)_ | Array of `{ symbol, jToken, supplyAPY, totalSupplyAPY, borrowAPY, tvlUSD }` (+ optional `miningAPY`, `miningRewardPerDay`, `stakingAPY`; requires `JUSTLEND_API_HOST` on `NETWORK=nile`) |
| `get_dashboard` | _(none)_ | Raw `data` object returned by `/justlend/markets/dashboard` (protocol supply/borrow/TVL/user counters; requires `JUSTLEND_API_HOST` on `NETWORK=nile`) |
| `get_supported_markets` | _(none)_ | 8-shortcut array for active `NETWORK` (`mainnet` or `nile`) — `{ symbol, jToken, underlying, decimals, isNative }` |
| `get_jtoken_details` | `jtokenAddr` · **required** | Raw `data` object returned by `/justlend/markets/jtokenDetails` (interest-rate-model params, reserves, utilization, mining rewards; requires `JUSTLEND_API_HOST` on `NETWORK=nile`) |
| `get_account_summary` | `address` · **required** | `{ address, liquidityUSD, shortfallUSD, isLiquidatable, status }` (`"SAFE"` or `"AT RISK"`; judge liquidation risk by `isLiquidatable` / `status` since `shortfallUSD` rounds to 2 decimals). Fails on non-zero Comptroller `errorCode` or non-success/malformed RPC payloads. Does **not** return `healthFactor`, `totalSupplyUSD`, `totalBorrowUSD`, or `positions[]` — use `get_account_data_from_api` for positions |
| `get_account_data_from_api` | `address` · **required** | Raw `data` object returned by `/justlend/account` (positions, per-market balances, accrued rewards; requires `JUSTLEND_API_HOST` on `NETWORK=nile`) |
| `get_trx_balance` | `address` · **required** | `{ address, balance }` — `balance` human-readable, e.g. `"123.456789 TRX"` |
| `get_token_balance` | `address` · **required**, `token` · **required** | `{ address, token, balance }` for bundled TRC20 shortcuts (`USDT`, `USDD`, …), or `{ address, balance }` for native `TRX`. Unknown symbols fail with `invalid_input` (never fall back to TRX) |
| `check_allowance` | `address` · **required**, `asset` · **required** | `{ asset, spender, allowance, needsApproval }`; native `TRX` → `{ asset, allowance: "Infinity", needsApproval: false, note }` |

> The bundled schema currently enforces JSON-string types and required fields, not a Base58Check validation. Callers should validate TRON addresses client-side with a full Base58Check checksum check (for example `TronWeb.isAddress()`; the regex `^T[1-9A-HJ-NP-Za-km-z]{33}$` checks shape only). Valid addresses include **EOA wallets, smart-contract addresses, and unactivated accounts**:
>
> - **Contract addresses can also hold TRC20 tokens** — query `get_token_balance` / on-chain `balanceOf(address)` directly for that address (*合约地址也可以持有代币，请按该地址查询 `balanceOf`*); never refuse a valid contract address (e.g. `TR7NHqjeKQxGTCi8q8ZY4pL8otSzgjLj6t`).
> - **Unactivated accounts** (e.g. `THqPF7q3z8mmP7tWA8286pgQzgwgAVFTf4`) may return `{}` on account-metadata lookups while `balanceOf(address)` returns `0`; report activation status and token balance separately rather than misclassifying the address as invalid.
> - `token`/`asset` are one of the 8 shortcut symbols resolved internally; `jtokenAddr` is a jToken contract address. Note that `invalid_input` is a generic parameter error (also returned for unknown token shortcuts such as `Unknown asset: STUB` or missing Nile API configuration) — inspect the error message/field rather than assuming the address is invalid.

### Error Handling

Tool failures return a versioned structured error rather than throwing — the client sees `isError: true`, and the same JSON object appears in text and `structuredContent`:

```json
{
  "schemaVersion": "1.0.0",
  "tool": "get_all_markets",
  "error": "HTTP 429 rate limit",
  "errorCode": "rate_limit",
  "retryable": true,
  "hint": "Retry this read after exponential backoff and respect any Retry-After value."
}
```

Stable codes and how to recover:

| `errorCode` | Retryable | Agent action |
|-------------|:---------:|--------------|
| `invalid_input` | No | Correct the tool name, address, or shortcut symbol before retrying. |
| `authentication` | No | Set a valid local `TRONGRID_API_KEY`, then retry. |
| `rate_limit` | Yes | Back off exponentially and respect `Retry-After`. |
| `transient` | Yes | Retry the read with exponential backoff. |
| `internal` | No | Inspect server stderr and arguments; do not loop automatically. |

All tools are read-only, so a failure never leaves partial on-chain state. Even so, auto-retry only when `retryable: true`; corrective errors should not be repeated unchanged.

## Security

- **Read-Only**: All tools use read-only contract calls (`triggerConstantContract`) or HTTP API queries. No transaction signing or state modifications.
- **API Key Only**: Only requires a TronGrid API key for blockchain read access. No wallet or private key needed.
- **Test First**: Use Nile testnet (`NETWORK=nile`) to verify queries before mainnet.

## Example Conversations

**"What are the best supply rates on JustLend?"**
→ AI calls `get_all_markets`, sorts by supply APY (includes mining rewards), presents ranking

**"Show me the JustLend protocol stats"**
→ AI calls `get_dashboard`, displays total TVL, supply/borrow volume, user count

**"Check if my position is safe"**
→ AI calls `get_account_summary`, inspects `isLiquidatable`, `status`, `liquidityUSD`, and `shortfallUSD`, warns if `isLiquidatable: true` / `status: "AT RISK"` (and calls `get_account_data_from_api` for per-market positions)

**"Check my full position with mining rewards"**
→ AI calls `get_account_data_from_api` for comprehensive position details including rewards

**"What is the TRX balance of address TXxx...?"**
→ AI calls `get_trx_balance`, returns balance

**"How much USDT do I have?"**
→ AI calls `get_token_balance` with token=USDT, returns balance

**"Show me detailed info for the jUSDT market"**
→ AI calls `get_jtoken_details`, returns interest rate model, reserves, utilization, mining rewards

**"What markets have mining rewards?"**
→ AI calls `get_all_markets`, filters by miningAPY > 0, presents markets with active rewards

## Troubleshooting

### TronGrid API Errors

Verify your `TRONGRID_API_KEY` is valid and not rate-limited. Get a key from [trongrid.io](https://www.trongrid.io/).

### Invalid Address vs. Contract / Unactivated Address

Validate TRON addresses client-side with a full Base58Check checksum check (for example `TronWeb.isAddress()` — regex alone only checks shape, not checksum). Note that `invalid_input` is a **generic parameter error** (it is also returned for unsupported shortcut symbols such as `Unknown asset: STUB`, unknown tool names, or missing `JUSTLEND_API_HOST` on Nile); always inspect the specific error message/field instead of attributing every `invalid_input` failure to the address:

- **Smart-contract addresses** are valid TRON addresses and can hold TRC20 tokens — pass them directly to `get_token_balance` / `balanceOf(address)` (*合约地址也可以持有代币，请按该地址查询 `balanceOf`*).
- **Unactivated accounts** are valid TRON addresses whose account-metadata lookup may return `{}` while TRC20 `balanceOf(address)` returns `0` — report activation status and token balance separately instead of treating them as invalid addresses.
