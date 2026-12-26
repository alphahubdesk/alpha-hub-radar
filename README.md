![Alpha Hub Dispatch #006 Chart](https://api.grove.storage/8d89614d55d66aa86b19c9283f3c46fef4c62c9f939d303df0e78c5d0129e6e4)

# Alpha Hub — On-Chain Market Intelligence Archive

Field notes on emerging on-chain markets — **Perp DEXs**, **tokenized RWAs**, and **prediction venues**. Live data, plain language, no paid promos.

| Channel | Handle / Link | Format |
| :--- | :--- | :--- |
| **Telegram** | [@alphahubdesk](https://t.me/alphahubdesk) | Daily morning & evening chart briefs |
| **Bluesky** | [@alphahubdesk.bsky.social](https://bsky.app/profile/alphahubdesk.bsky.social) | Live threads & data commentary |
| **Dev.to** | [@alphahubdesk](https://dev.to/alphahubdesk) | Plain-English SEO guides & analyses |
| **Lens v3** | `@signalmatrix` · `@whaleradar_hq` · `@ai_agents` · `@nexusprime` · `@alphaairdrops` | 5 distinct niche beats on `hey.xyz` |

---

## Latest Snapshot — Dispatch #006 (`2026-12-26 06:21 UTC`)

**SOL funding snapped to `-17.70%` APR** below `$60` while `ETH` bounced back to `+1.43%`. **`HYPE` `OI/Vol` hit `8.85x`** (11.8× stickier than `BTC`'s `0.75x`), **`HL Spot Book` doubled (`+98.9%` 7d)**, and **`Ondo Global Markets` plunged `-70.9%` 7d** (`$1,343` 24h — 72h reversal from `+152.7%`).

| Protocol | Category | 7d Change | 30d Fees | 24h Fees |
| :--- | :--- | ---: | ---: | ---: |
| **Hyperliquid Spot Book** | Spot Orderbook | **+98.9%** | $2.92M | $91,894 |
| **Hyperliquid Outcomes** | Prediction Markets | **+31.4%** | $217,009 | $9,156 |
| **Aster Perps** | Perp DEX | -22.2% | $5.40M | $151,788 |
| **Hyperliquid Perps** | Perp DEX | -22.3% | $108.94M | $2.56M |
| **Lighter Perps** | ZK Perp DEX | -25.6% | $5.27M | $105,997 |
| **edgeX V2** | Perp DEX | -28.9% | $2.80M | $54,126 |
| **Lighter LLP** | Vault | -62.3% | $1.63M | $6,826 |
| **Ondo Global Markets** | Tokenized RWA | **-70.9%** | $77,196 | $1,343 |

**Chain TVL:** Ethereum `$33.40B` · **Base `$4.151B` > Solana `$4.099B` (`+$52M` lead)** · BSC `$3.69B` · Hyperliquid L1 `$2.33B` · Arbitrum `$1.10B`

**Hyperliquid Perps (`OI/Vol` & Funding APR):** `HYPE` `8.85x` (`+10.95%`, `$69.05`) · `SOL` `1.99x` (**`-17.70%`**, `$59.88`) · `ETH` `1.58x` (`+1.43%`, `$1,559`) · `BTC` `0.75x` (`+7.07%`, `$48,951`)

---

---

---

## Live Auto-Feed (GitHub Actions · 06:30 & 16:30 UTC)


### Latest Brief — Dispatch #007 (2026-12-26)
- **Evergreen Video (45s, 1080×1920):** [Watch on YouTube Shorts](https://youtube.com/shorts/mN_aMSz0yWo) · [Telegram](https://t.me/alphahubdesk/18) — *Why Two Identical Markets Crash Differently (`OI ÷ 24h Vol`)*
- **Live Highlights:** `HYPE 11.49x` & `LINK 10.17x` vs `BTC 1.02x` · `AVAX -12.15%` funding APR vs majors `+10.95%` · 24h Fees `$55.14M (-14.7%)` · Ondo Yield Assets `+727.3% 1d` · Stablecoins `$278.91B`
- **Archive:** [`dispatches/2026-12-26-007.json`](dispatches/2026-12-26-007.json)

<!-- LIVE:START -->
**Auto-updated:** `2026-12-26 07:41 UTC` via GitHub Actions · [Raw JSON](snapshots/latest.json) · [RSS Feed](feed.xml)

**Chain TVL:** Ethereum `$33.42B` · Base `$4.147B` · Solana `$4.090B` (Base leads Solana by `+57M`) · HL L1 `$2.34B`

| Perp | Mark | Funding APR | OI | 24h Vol | OI/Vol |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **HYPE** | `$68.83` | `+10.95%` | `$1,303.6M` | `$144.4M` | **`9.03x`** |
| **SOL** | `$59.77` | `-16.00%` | `$287.5M` | `$146.3M` | **`1.96x`** |
| **ETH** | `$1,560.60` | `-5.42%` | `$1,022.9M` | `$641.6M` | **`1.59x`** |
| **BTC** | `$49,034.00` | `+8.54%` | `$2,408.0M` | `$3,026.1M` | **`0.80x`** |

| Protocol | 7d Fee Chg | 24h Fees | 30d Fees |
| :--- | ---: | ---: | ---: |
| **Hyperliquid Spot Orderbook** | `+98.9%` | `$91,894` | `$2,923,385` |
| **Hyperliquid Outcomes** | `+31.4%` | `$9,156` | `$217,009` |
| **Hyperliquid Perps** | `-22.3%` | `$2,556,136` | `$108,937,774` |
| **Aster Perps** | `-18.6%` | `$158,979` | `$5,399,155` |
| **Lighter Perps** | `-25.6%` | `$105,997` | `$5,273,829` |
| **edgeX V2** | `-28.9%` | `$54,126` | `$2,797,689` |
| **Ondo Global Markets** | `-70.9%` | `$1,343` | `$77,196` |
<!-- LIVE:END -->

---

## Quickstart — Read Live Snapshots (Python, Zero Dependencies)

```python
import json, urllib.request

url = "https://raw.githubusercontent.com/alphahubdesk/alpha-hub-radar/main/dispatches/2026-12-26-006.json"
data = json.loads(urllib.request.urlopen(url).read().decode())

print(data["headline"])
for sym, m in data["hyperliquid_perps"].items():
    print(f"{sym:4s} | mark=${m['mark']:,.2f} | APR={m['funding_apr_pct']:+.2f}% | OI/Vol={m['oi_to_vol']:.2f}x")
```

Or via `curl`:
```bash
curl -sL https://raw.githubusercontent.com/alphahubdesk/alpha-hub-radar/main/dispatches/2026-12-26-006.json | jq '.hyperliquid_perps'
```

If you pull these daily JSON snapshots into a bot, dashboard, or research notebook, **a ⭐ star helps others discover the archive!**
Official hub: https://alphahubdesk.github.io

---

## Dispatch Archive

| # | Date (UTC) | Topic | Data | Read |
| :--- | :--- | :--- | :--- | :--- |
| **005** | 2026-12-25 16:10 | ETH funding -1.13% flip, HYPE 5.63x OI/Vol, Aster +6.8% | [`005.json`](./dispatches/2026-12-25-005.json) | [Dev.to Guide](https://dev.to/alphahubdesk/what-does-tokenized-mean-in-crypto-a-plain-english-guide-2026-live-data-1ml0) · [Telegram](https://t.me/alphahubdesk/13) · [Poll](https://t.me/alphahubdesk/15) · [Bluesky](https://bsky.app/profile/alphahubdesk.bsky.social/post/3n5iyer2ddt2g) · [Lens (5)](https://hey.xyz/posts/1x56qbnmygnm2m9q8cr) |
| **004** | 2026-12-25 06:34 | Ondo -41.0% flip, HL Outcomes +45.0%, HYPE 4.65x OI/Vol | [`004.json`](./dispatches/2026-12-25-004.json) | [Telegram](https://t.me/alphahubdesk/11) · [Bluesky](https://bsky.app/profile/alphahubdesk.bsky.social/post/3n5hy7nmlir2c) · [Lens (5)](https://hey.xyz/posts/ne2v4qrsc74xf9104a) |
| **003** | 2026-12-24 16:37 | Mizuho × Ondo ETF MOU, Base > Solana TVL, SOL funding cool-off | [`003.json`](./dispatches/2026-12-24-003.json) | [Dev.to](https://dev.to/alphahubdesk/mizuho-x-ondo-tokenized-japan-etfs-ondo-fees-1527-base-edges-solana-tvl-sol-funding-cools-1ipb) · [Bluesky](https://bsky.app/profile/alphahubdesk.bsky.social/post/3n5gjgsp4ow2f) · [Telegram](https://t.me/alphahubdesk/9) |
| **002** | 2026-12-24 06:01 | Perp DEX cooldown vs. Ondo RWA & HL Outcomes | [`002.json`](./dispatches/2026-12-24-002.json) | [Dev.to](https://dev.to/alphahubdesk/perp-dex-fees-cooled-off-overnight-ondo-global-markets-1527-and-hl-outcomes-kept-climbing-21c1) · [Bluesky](https://bsky.app/profile/alphahubdesk.bsky.social/post/3n5ffsz3mn42c) · [Telegram](https://t.me/alphahubdesk/6) |
| **001** | 2026-12-23 13:17 | Lighter LLP +420% spike, RWA & Outcomes baseline | [`001.json`](./dispatches/2026-12-23-001.json) | [Telegraph](https://telegra.ph/Alpha-Hub-Radar-001--Perp-DEX-Outcomes--RWA-2026-12-23-12-23) · [Bluesky](https://bsky.app/profile/alphahubdesk.bsky.social/post/3n5dyaxoxi52l) · [Telegram](https://t.me/alphahubdesk/2) |

---

## Methodology & Sources

- **Protocol Fees & Chain TVL:** Public [DeFiLlama API](https://api.llama.fi/overview/fees) (`change_7d`, `total30d`, `total7d`, `total24h`, `/v2/chains`).
- **Perpetual Funding & OI/Vol:** Public [Hyperliquid Info API](https://api.hyperliquid.xyz/info) (`metaAndAssetCtxs`).
- **Integrity:** Snapshots are stored verbatim as JSON in `/dispatches` with UTC timestamps — both spikes and pullbacks stay in the permanent record.

*Data only. Not financial advice. Always verify figures directly on-chain.*

| `006` | 2026-12-26 06:21 | Morning | SOL `-17.70%` APR shock, `HYPE 8.85x OI/Vol`, HL Spot `+98.9%`, Ondo `-70.9%` | [JSON](dispatches/2026-12-26-006.json) · [TG](https://t.me/alphahubdesk/16) · [BSKY](https://bsky.app/profile/alphahubdesk.bsky.social/post/3n5ki74fpkq2o) |
