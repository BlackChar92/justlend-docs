---
title: Withdraw on JustLend
description: How users redeem supplied assets on JustLend — by jToken amount (`redeem`) or by exact underlying amount (`redeemUnderlying`), subject to market liquidity and collateral constraints.
---

# Withdraw

!!! info "About this page"
    * **Protocol:** JustLend
    * **Network:** TRON Mainnet 
    * **Scope:** user-facing withdraw / redeem flow — liquidity and collateral preconditions, two redeem variants (by jToken units vs. by exact underlying). 
    * **Units:** jToken amounts use **8 decimals** regardless of underlying; underlying amounts use the token's own decimals. 
    * **Related contracts:** [SBM `redeem` / `redeemUnderlying`](../../developers/supply_and_borrow_market/sbm.md) and the [Comptroller liquidity check](../../developers/supply_and_borrow_market/comptroller.md#get-account-liquidity).


JustLend empowers users to manage their assets effectively by enabling the withdrawal of supplied tokens. Suppliers can withdraw their tokens as long as there is sufficient liquidity in the reserve. The withdrawal amount is determined by the availability of underlying assets and the user’s ability to maintain a sufficient collateral ratio for any active borrow positions.

When withdrawing with an active borrow position, it’s essential to carefully manage your collateralisation ratio to avoid liquidation. Reducing collateral will decrease the health status and increasing the risk of liquidation.

#### To stay safe:
* **Monitor Your Risk Value:** Ensure your risk value remains health even after the withdrawal;
* **Stay Below the Liquidation Threshold:** Check that your account maintains sufficient collateral to avoid crossing the liquidation parameters;
* **Plan Withdrawals Carefully:** Assess the impact of each withdrawal on your overall borrow position to prevent unintentional liquidation risks.


### **How Do I Withdraw Assets**

* Connect your Web3 wallet on TronLink or other supported wallet app to the JustLend([https://justlend.org](https://justlend.org)).
* To Withdraw Asset on SBM V1:
    * Navigate to **“SBM V1”**, choose the asset you wish to withdraw, then click **「Withdraw」** under supplied assets.
    * Enter the amount you want to withdraw, then click **「Withdraw」** and confirm the transaction.
* To Withdraw Asset on SBM V2:
    * Navigate to **“SBM V2”**, select the withdrawal asset under **All Supply Vaults**, then click **「Details」**.
    * Choose **Withdraw**, enter the withdrawal amount, then click **「Withdraw」**.


### Developer reference

- Contract function (by jToken units): [`redeem(redeemTokens)`](../../developers/supply_and_borrow_market/sbm.md#redeem) — burns the specified jToken amount and returns the equivalent underlying.
- Contract function (by exact underlying amount): [`redeemUnderlying(redeemAmount)`](../../developers/supply_and_borrow_market/sbm.md#redeemunderlying) — burns enough jTokens to return exactly `redeemAmount` of underlying.
- **Failure semantics (do not assume every rejection reverts):** On SBM V1 (`jToken`), `redeem` and `redeemUnderlying` do **not** always revert when rejected (for example, when collateral liquidity falls below borrow requirements or market cash is insufficient). Protocol-level rejections commonly complete on-chain without reverting, return a **non-zero error code**, and emit a `Failure(uint error, uint info, uint detail)` event — only specific hard exceptions revert (see [SBM `redeem` / `redeemUnderlying`](../../developers/supply_and_borrow_market/sbm.md#redeem)).
- **Pre-check & post-verification:** Check [`getAccountLiquidity(account)`](../../developers/supply_and_borrow_market/comptroller.md#get-account-liquidity) before withdrawing collateral. After broadcasting, **never treat a non-reverted transaction alone as a successful withdrawal** — verify the return code is `0`, confirm a `Redeem` event (and no `Failure` event) in the receipt logs, and verify the actual jToken and underlying token balance changes on-chain.
- Live runnable example: [Redeem by jToken vs underlying — TronWeb](../../developers/supply_and_borrow_market/sbm.md#examples-tronweb).
