![Alpha Hub Dispatch #003 Cover](https://api.grove.storage/d7e1bc39dbc45f0868ef290837d768e06b3f87a6f6c558a0be01430c372b3321)

# Alpha Hub — On-Chain Market Intelligence Archive

Field notes on emerging on-chain markets — **Perp DEXs**, **tokenized RWAs**, and **prediction venues**. Live data, plain language, no paid promos.

| Channel | Handle / Link | Format |
| :--- | :--- | :--- |
| **Telegram** | [@alphahubdesk](https://t.me/alphahubdesk) | Concise daily mobile briefings |
| **Bluesky** | [@alphahubdesk.bsky.social](https://bsky.app/profile/alphahubdesk.bsky.social) | Charts & conversational threads |
| **Dev.to** | [@alphahubdesk](https://dev.to/alphahubdesk) | Full essays & methodology |

---

## Latest Snapshot — Dispatch #003 (`2026-12-24 16:37 UTC`)

On **Dec 23, 2026**, **Ondo Finance** signed an MOU with **Asset Management One** (Mizuho / Dai-ichi Life, ~$500B–$554B AUM) to explore tokenizing Japanese ETFs for eligible non-US/non-Japan investors. Live fees show **Ondo Global Markets (+152.7% 7d)** and **Hyperliquid Outcomes (+36.1% 7d)** leading while major perp venues cool off.

| Protocol | Category | 7d Change | 30d Fees | 24h Fees |
| :--- | :--- | ---: | ---: | ---: |
| **Ondo Global Markets** | Tokenized RWA | **+152.7%** | $70,254 | $6,081 |
| **Hyperliquid Outcomes** | Prediction Markets | **+36.1%** | $215,447 | $7,737 |
| **Lighter Perps** | ZK Perp DEX | -6.0% | $5.31M | $133,002 |
| **Hyperliquid Perps** | Perp Leader | -11.1% | $110.82M | $2.97M |
| **Aster Perps** | Perp DEX | -27.1% | $5.45M | $143,675 |
| **edgeX V2** | Perp DEX | -27.5% | $2.81M | $46,346 |
| **Lighter LLP** | LP Pool | -78.0% | $1.67M | $10,034 |

**Chain TVL (`16:37 UTC`):** `Ethereum $33.45B` · **`Base $4.17B`** > `Solana $4.13B` · `BSC $3.73B` · `Hyperliquid L1 $2.32B`  
**Hyperliquid Funding APR (`16:37 UTC`):** `BTC +10.95%` · `ETH +10.95%` · `HYPE +10.95%` · **`SOL +1.58%`**

![Alpha Hub Dispatch #003 Chart](https://api.grove.storage/8fe36ec457fd2f14ebc0213b25ce22968b89ef028f455f58e9ba71e237a7f2a7)

---

## Dispatch Archive

| # | Date (UTC) | Topic | Data | Read |
| :--- | :--- | :--- | :--- | :--- |
| **004** | 2026-12-25 06:34 | Ondo -41.0% flip, HL Outcomes +45.0%, HYPE 4.65x OI/Vol | [`004.json`](./dispatches/2026-12-25-004.json) | [Telegram](https://t.me/alphahubdesk/11) · [Bluesky](https://bsky.app/profile/alphahubdesk.bsky.social/post/3n5hy7nmlir2c) · [Lens (5)](https://hey.xyz/posts/ne2v4qrsc74xf9104a) |
| **003** | 2026-12-24 16:37 | Mizuho × Ondo ETF MOU, Base > Solana TVL, SOL funding cool-off | [`003.json`](./dispatches/2026-12-24-003.json) | [Dev.to](https://dev.to/alphahubdesk/mizuho-x-ondo-tokenized-japan-etfs-ondo-fees-1527-base-edges-solana-tvl-sol-funding-cools-1ipb) · [Bluesky](https://bsky.app/profile/alphahubdesk.bsky.social/post/3n5gjgsp4ow2f) · [Telegram](https://t.me/alphahubdesk/9) |
| **002** | 2026-12-24 06:01 | Perp DEX cooldown vs. Ondo RWA & HL Outcomes | [`002.json`](./dispatches/2026-12-24-002.json) | [Dev.to](https://dev.to/alphahubdesk/perp-dex-fees-cooled-off-overnight-ondo-global-markets-1527-and-hl-outcomes-kept-climbing-21c1) · [Bluesky](https://bsky.app/profile/alphahubdesk.bsky.social/post/3n5ffsz3mn42c) · [Telegram](https://t.me/alphahubdesk/6) |
| **001** | 2026-12-23 13:17 | Lighter LLP +420% spike, RWA & Outcomes baseline | [`001.json`](./dispatches/2026-12-23-001.json) | [Telegraph](https://telegra.ph/Alpha-Hub-Radar-001--Perp-DEX-Outcomes--RWA-2026-12-23-12-23) · [Bluesky](https://bsky.app/profile/alphahubdesk.bsky.social/post/3n5dyaxoxi52l) · [Telegram](https://t.me/alphahubdesk/2) |

---

## Methodology & Sources

- **Protocol Fees & Chain TVL:** Public [DeFiLlama API](https://api.llama.fi/overview/fees) (`change_7d`, `total30d`, `total7d`, `total24h`, `/v2/chains`).
- **Perpetual Funding:** Public [Hyperliquid Info API](https://api.hyperliquid.xyz/info) (`metaAndAssetCtxs`), annualized as `hourly_rate × 24 × 365 × 100`.
- **Integrity:** Snapshots are stored verbatim as JSON in `/dispatches` with UTC timestamps — both spikes and pullbacks stay in the permanent record.

*Data only. Not financial advice. Always verify figures directly on-chain.*
