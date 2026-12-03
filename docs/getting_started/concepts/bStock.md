## bStock on SBM V2 (BNB Smart Chain)

JustLend SBM V2 extends its decentralized lending protocol to BNB Smart Chain (BSC) with the **bStock Vault**, the platform's first natively integrated Real-World Asset (RWA) market. bStocks are regulated tokenized securities backed 1:1 by underlying U.S. shares held with a licensed custodian. Through this deployment, eligible users on BSC can supply bStocks to supported Vaults. Borrowing is currently unavailable during the trial phase. When the trial phase ends, users will be able to deposit collateral and borrow supported bStocks. Lending yield depends on actual borrowing activity in the underlying markets.

> **Note:** SBM V2 on BNB Smart Chain is still in its trial phase. Borrow market operations are temporarily unavailable.
<br>

### What is bStock?

bStock is a family of tokenized securities issued by BTech Holdings Limited, under the Abu Dhabi Global Market (ADGM) regulatory framework. Each bStock provides economic exposure to a U.S.-listed stock or ETF backed by underlying securities held with a regulated custodian. The raw on-chain token amount and the multiplier-adjusted amount may differ following corporate actions; one raw token does not necessarily correspond to one underlying share.

- **Regulated:** bStocks are admitted to the FSRA Official List following prospectus approval by ADGM's Financial Services Regulatory Authority.
- **Verifiable backing:** Backing can be checked on Binance's Proof of Collateral page.
- **Built for DeFi:** bStocks are BEP-20 tokens on BNB Smart Chain that integrate BEP-677, a token standard for real-world assets.
- **Corporate actions on-chain:** Dividend reinvestment, stock splits and reverse stock splits are reflected automatically through an on-chain Multiplier that adjusts the display amount without changing raw on-chain balances. JustLend currently displays raw bStock token amounts.

*bStocks are certificates representing certain financial instruments. They are not stocks or shares and do not give holders direct ownership of the underlying company.*

### Why use bStock on SBM V2?

SBM V2 turns idle bStock into a yield-earning position while you keep exposure to the underlying stock.

- **Earning lending yield:** Supplied bStocks can earn interest when borrowed through the underlying markets. Borrowing is currently unavailable during the trial phase.
- **Keep your stock exposure:** Your supplied bStock still tracks the underlying share price, and corporate-action adjustments continue to apply.
- **Low cost, fast execution:** BNB Smart Chain offers fast block times and low gas fees, so supplying and withdrawing costs little.
- **Self-custody:** Supply directly from any BNB Smart Chain wallet compatible with the SBM V2; no brokerage account is required.

### How does the bStock Vault work?

Each bStock Vault pools a supported bStock asset from suppliers and allocates liquidity to its configured lending markets. When borrowing is available, borrowers can deposit supported collateral, such as USDT, to borrow that bStock asset. Interest accrued in the underlying markets contributes to the Vault's returns. Borrowing is currently unavailable during the trial phase.

- **Interest Rates:** Dynamically adjust according to each underlying market's utilization and interest rate model—higher borrowing demand generates higher yields for suppliers.
- **Oracle Pricing:** Sourced from oracle feeds with built-in safeguards against abnormal price deviations, including surges during U.S. market off-hours.
- **Collateral & Liquidation:** Borrowers must maintain their collateral above the required ratio; any position falling below the liquidation threshold is subject to liquidation.
- **Withdrawals:** Suppliers can withdraw their bStock at any time, subject to available Vault liquidity.

### Eligibility and compliance

The bStock Vault is open only to eligible users in permitted jurisdictions. The JustLend interface requires users to acknowledge the applicable access restrictions. Separately, the bStock issuer (not in any way associated or affiliated with JustLend) may enforce token-level transfer restrictions, including address blacklisting; these controls do not replace application-level eligibility and geographic restrictions.

- **Restricted Jurisdictions:** bStock is not offered to U.S. Persons or residents of restricted jurisdictions, with compliance controls in place to block unauthorized access.
- **Secondary Market Only:** In accordance with the issuer's ADGM prospectus, bStock is accessible to eligible users strictly on a secondary-market basis.
- **Access Restrictions:** JustLend reserves the right to restrict, suspend, or revoke access to the bStock Vault as required by applicable laws, regulations, or compliance policies.
<br>

### Disclaimer

> bStocks Tokenized Securities ("bStocks") supported on JustLend SBM V2 are classified as Certificates representing certain Financial Instruments. bStocks are not stocks or shares, and bStocks do not allow holders or protocol participants to directly own a share or stock in the underlying listed company. bStocks do not represent any affiliation with, or endorsement by, the underlying asset's issuer. bStocks are offered through an Approved Prospectus in the ADGM and are not offered in any other jurisdiction. No public offer is made outside of the ADGM. Markets and functionalities involving Tokenized Securities on JustLend SBM V2 are available only to eligible users in permitted jurisdictions on a secondary market and decentralized lending/borrowing basis only. It is your sole responsibility to ensure that accessing, supplying, borrowing, collateralizing, or otherwise transacting in Tokenized Securities is lawful in your jurisdiction before proceeding. Accessing or interacting with this product from a jurisdiction in which it is prohibited or restricted does not create any liability or obligation on the part of JustLend, or any of its interface operators or contributors. We may restrict, suspend, block, reject, or terminate access to the JustLend SBM V2 interface or related services if we determine, in our sole discretion, that your access or transaction may breach applicable law, product restrictions, eligibility criteria, sanctions requirements, or the relevant offering documents.
>
> No information displayed on JustLend SBM V2 in connection with Tokenized Securities is intended as an offer, solicitation, promotion, recommendation, or invitation to buy, sell, supply, borrow, or otherwise transact in securities in any jurisdiction. Tokenized Securities and any related JustLend SBM V2 markets are not offered, sold, distributed, made available, or accessible in the United States or to, or for the account or benefit of, U.S. persons. The Tokenized Securities have not been and will not be registered under the U.S. Securities Act of 1933 or any U.S. state securities laws, and a public offering of bStocks will not be conducted in the United States or any other jurisdiction (other than the ADGM). By accessing or interacting with bStocks markets on JustLend SBM V2, you represent and warrant that you are not a U.S. person, are not located in the United States, are not acting for the account or benefit of any U.S. person, and will not access, supply, borrow, use as collateral, liquidate, transfer, redeem, or otherwise transact in Tokenized Securities via JustLend SBM V2 from within the United States.
