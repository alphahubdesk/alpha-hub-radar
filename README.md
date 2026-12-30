![Alpha Hub Dispatch #008 Chart](https://api.grove.storage/304b668b61568b10aa33e47674ffbf954266e474ee6fa13aa83bcd6b205f506e)

# Alpha Hub — Open Market Data & Intelligence Archive

Field notes on emerging markets — **Perp DEXs**, **tokenized RWAs**, **macro liquidity**, and **prediction venues**. Live public data, plain language, zero paid promos.

> **Operating Standard (`v2.5 LOCKED`):** See [`PLAYBOOK.md`](PLAYBOOK.md) — final 24-hour staggered AFT schedule, anti-spam rules & 30/60/90-day gates.

| Channel | Handle / Link | Format |
| :--- | :--- | :--- |
| **YouTube** | [@alphahubdesk](https://youtube.com/@alphahubdesk) | Evergreen visual Shorts & deep explainers |
| **Telegram** | [@alphahubdesk](https://t.me/alphahubdesk) | Daily morning & evening briefs with charts |
| **Bluesky** | [@alphahubdesk.bsky.social](https://bsky.app/profile/alphahubdesk.bsky.social) | Live threads & data commentary |
| **Dev.to** | [@alphahubdesk](https://dev.to/alphahubdesk) | Code-first Python tutorials + video walkthroughs |
| **Lens v3** | `@signalmatrix` · `@whaleradar_hq` · `@ai_agents` · `@nexusprime` · `@alphaairdrops` | 5 distinct niche beats on `hey.xyz` |
| **Hub** | [alphahubdesk.github.io](https://alphahubdesk.github.io) | Official portal & directory |

---

## Latest Brief — Dispatch #008 (`2026-12-27`)

**Who Actually Makes the Most Money in Crypto?** — Two stablecoin issuers capture **`43.8%`** of all daily crypto protocol fees (**`$23.85M/d`**, **`$713.6M/30d`**) — **`6.6x`** Hyperliquid's `$108.4M` 30-day revenue.

- **45s Visual Brief #002:** [Watch on YouTube Shorts](https://youtube.com/shorts/tcbiw0ZTh9o) · [Telegram](https://t.me/alphahubdesk/21)
- **Python Tutorial (Zero API Keys):** [Track Stablecoin Yield vs DEX Fees on Dev.to](https://dev.to/alphahubdesk/who-makes-the-most-money-in-crypto-track-stablecoin-yield-vs-dex-fees-in-45-lines-of-python-53e0)
- **NY Fed SOFR:** **`4.19%`** on **`$3.241T`** daily volume (`2026-12-23`) · Stablecoins **`$279.07B`** (`USDT $169.33B`, `USDC $69.23B` = `85.5%`)
- **Prediction Markets:** `Polymarket US` `$3.86M` + `Intl` `$1.05M` = **`$4.91M/24h`** (`3x` Hyperliquid today) · `Fragment` `$2.65M` (`+118.5% 7d`)
- **Perps & Bitcoin:** `SUI` funding **`-20.15% APR`** · `LINK` `24.49x` OI/Vol · BTC block **`#981,802`** (`1 sat/vB` all tiers, retarget `-4.47%`)
- **Read Across the Ring:** [Telegram](https://t.me/alphahubdesk/22) · [Bluesky Thread](https://bsky.app/profile/alphahubdesk.bsky.social/post/3n5n2zdumzv2l) · [Lens: @signalmatrix](https://hey.xyz/posts/30cqm7dntfvt4jj9jdb) · [@whaleradar_hq](https://hey.xyz/posts/35ea4rz4ph1xgqdca90) · [@ai_agents](https://hey.xyz/posts/3pnwnkgt4rbcxwg4fz1) · [@nexusprime](https://hey.xyz/posts/2hytc18ypjm2an17qa3) · [@alphaairdrops](https://hey.xyz/posts/14wqmb1hj9029gb92yw)
- **Archive:** [`dispatches/2026-12-27-008.json`](dispatches/2026-12-27-008.json)

---

<!-- LIVE:START -->
**Auto-updated:** `2026-12-30 14:37 UTC` via GitHub Actions · [Raw JSON](snapshots/latest.json) · [RSS Feed](feed.xml)

**Chain TVL:** Ethereum `$33.29B` · Base `$4.156B` · Solana `$4.118B` (Base leads Solana by `+38M`) · HL L1 `$2.26B`

| Perp | Mark | Funding APR | OI | 24h Vol | OI/Vol |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **HYPE** | `$65.70` | `+10.95%` | `$1,238.9M` | `$513.9M` | **`2.41x`** |
| **SOL** | `$60.53` | `+10.95%` | `$293.3M` | `$99.7M` | **`2.94x`** |
| **ETH** | `$1,586.20` | `+10.95%` | `$1,013.0M` | `$525.9M` | **`1.93x`** |
| **BTC** | `$48,883.00` | `+10.95%` | `$2,646.3M` | `$2,119.5M` | **`1.25x`** |

| Protocol | 7d Fee Chg | 24h Fees | 30d Fees |
| :--- | ---: | ---: | ---: |
| **Hyperliquid Spot Orderbook** | `-18.1%` | `$69,299` | `$2,816,716` |
| **Hyperliquid Outcomes** | `+20.6%` | `$7,015` | `$208,781` |
| **Hyperliquid Perps** | `-39.7%` | `$2,476,524` | `$107,474,729` |
| **Aster Perps** | `-25.1%` | `$130,141` | `$5,419,147` |
| **Lighter Perps** | `-57.9%` | `$105,484` | `$5,378,851` |
| **edgeX V2** | `-45.8%` | `$38,073` | `$2,825,462` |
| **Ondo Global Markets** | `+44.4%` | `$8,809` | `$96,933` |
<!-- LIVE:END -->

---

## Quickstart — Read Live Snapshots (Python, Zero Dependencies)

```python
import json, urllib.request

url = "https://raw.githubusercontent.com/alphahubdesk/alpha-hub-radar/main/dispatches/2026-12-27-008.json"
data = json.loads(urllib.request.urlopen(url).read().decode())
print(data["headline"])
for sym, m in data["hyperliquid_perps"].items():
    print(f"{sym:4s} | mark=${m['mark']:,.2f} | APR={m['funding_apr_pct']:+.2f}% | OI/Vol={m['oi_to_vol']:.2f}x")
```

Or via `curl`:

```bash
curl -sL https://raw.githubusercontent.com/alphahubdesk/alpha-hub-radar/main/dispatches/2026-12-27-008.json | jq '.hyperliquid_perps'
```

If you pull these daily JSON snapshots into a bot, dashboard, or research notebook, **a ⭐ star helps others discover the archive!**

Official hub: https://alphahubdesk.github.io

---

## Dispatch Archive

| # | Date (UTC) | Topic | Data | Read |
| :--- | :--- | :--- | :--- | :--- |
| **008** | 2026-12-27 06:59 | Tether + Circle 43.8% of crypto fees, SOFR 4.19%, Polymarket 3x HL, SUI -20.15% | [`008.json`](./dispatches/2026-12-27-008.json) | [Dev.to](https://dev.to/alphahubdesk/who-makes-the-most-money-in-crypto-track-stablecoin-yield-vs-dex-fees-in-45-lines-of-python-53e0) · [Telegram](https://t.me/alphahubdesk/22) · [YouTube Short](https://youtube.com/shorts/tcbiw0ZTh9o) · [Video](https://t.me/alphahubdesk/21) · [Bluesky](https://bsky.app/profile/alphahubdesk.bsky.social/post/3n5n2zdumzv2l) · [Lens (5)](https://hey.xyz/posts/30cqm7dntfvt4jj9jdb) |
| **007** | 2026-12-26 16:00 | Sticky leverage vs fast flow (OI/Vol), AVAX -12.15%, Ondo Yield +727% | [`007.json`](./dispatches/2026-12-26-007.json) | [YouTube Short](https://youtube.com/shorts/44NgbucmSBY) · [Dev.to](https://dev.to/alphahubdesk/fetch-live-hyperliquid-funding-apr-defillama-fees-in-40-lines-of-python-no-api-key-503i) · [Telegram](https://t.me/alphahubdesk/19) · [Bluesky](https://bsky.app/profile/alphahubdesk.bsky.social/post/3n5lb7poixe2o) · [Lens (5)](https://hey.xyz/posts/12fb1hxfs7g0zym7zpn) |
| **006** | 2026-12-26 06:21 | SOL -17.70% APR shock, HYPE 8.85x OI/Vol, HL Spot +98.9%, Ondo -70.9% | [`006.json`](./dispatches/2026-12-26-006.json) | [Telegram](https://t.me/alphahubdesk/16) · [Bluesky](https://bsky.app/profile/alphahubdesk.bsky.social/post/3n5ki74fpkq2o) |
| **005** | 2026-12-25 16:10 | ETH funding -1.13% flip, HYPE 5.63x OI/Vol, Aster +6.8% | [`005.json`](./dispatches/2026-12-25-005.json) | [Dev.to Guide](https://dev.to/alphahubdesk/what-does-tokenized-mean-in-crypto-a-plain-english-guide-2026-live-data-1ml0) · [Telegram](https://t.me/alphahubdesk/13) · [Poll](https://t.me/alphahubdesk/15) · [Bluesky](https://bsky.app/profile/alphahubdesk.bsky.social/post/3n5iyer2ddt2g) · [Lens (5)](https://hey.xyz/posts/1x56qbnmygnm2m9q8cr) |
| **004** | 2026-12-25 06:34 | Ondo -41.0% flip, HL Outcomes +45.0%, HYPE 4.65x OI/Vol | [`004.json`](./dispatches/2026-12-25-004.json) | [Telegram](https://t.me/alphahubdesk/11) · [Bluesky](https://bsky.app/profile/alphahubdesk.bsky.social/post/3n5hy7nmlir2c) · [Lens (5)](https://hey.xyz/posts/ne2v4qrsc74xf9104a) |
| **003** | 2026-12-24 16:37 | Mizuho × Ondo ETF MOU, Base > Solana TVL, SOL funding cool-off | [`003.json`](./dispatches/2026-12-24-003.json) | [Dev.to](https://dev.to/alphahubdesk/mizuho-x-ondo-tokenized-japan-etfs-ondo-fees-1527-base-edges-solana-tvl-sol-funding-cools-1ipb) · [Bluesky](https://bsky.app/profile/alphahubdesk.bsky.social/post/3n5gjgsp4ow2f) · [Telegram](https://t.me/alphahubdesk/9) |
| **002** | 2026-12-24 06:01 | Perp DEX cooldown vs. Ondo RWA & HL Outcomes | [`002.json`](./dispatches/2026-12-24-002.json) | [Dev.to](https://dev.to/alphahubdesk/perp-dex-fees-cooled-off-overnight-ondo-global-markets-1527-and-hl-outcomes-kept-climbing-21c1) · [Bluesky](https://bsky.app/profile/alphahubdesk.bsky.social/post/3n5ffsz3mn42c) · [Telegram](https://t.me/alphahubdesk/6) |
| **001** | 2026-12-23 13:17 | Lighter LLP +420% spike, RWA & Outcomes baseline | [`001.json`](./dispatches/2026-12-23-001.json) | [Telegraph](https://telegra.ph/Alpha-Hub-Radar-001--Perp-DEX-Outcomes--RWA-2026-12-23-12-23) · [Bluesky](https://bsky.app/profile/alphahubdesk.bsky.social/post/3n5dyaxoxi52l) · [Telegram](https://t.me/alphahubdesk/2) |

---

## Methodology & Sources

- **Macro Rates:** Official [NY Fed SOFR API](https://markets.newyorkfed.org/api/rates/secured/sofr/last/1.json).
- **Protocol Fees, Stablecoins & Chain TVL:** Public [DeFiLlama API](https://api.llama.fi/overview/fees) (`change_7d`, `total30d`, `total7d`, `total24h`, `/v2/chains`).
- **Perpetual Funding & OI/Vol:** Public [Hyperliquid Info API](https://api.hyperliquid.xyz/info) (`metaAndAssetCtxs`).
- **Bitcoin Mempool:** Public [mempool.space API](https://mempool.space/api).
- **Integrity:** Snapshots are stored verbatim as JSON in `/dispatches` with UTC timestamps — both spikes and pullbacks stay in the permanent record.

*Data only. Not financial advice. Always verify figures directly on-chain.*
