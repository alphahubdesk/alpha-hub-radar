![Alpha Hub Dispatch #007 Chart](https://api.grove.storage/81b910fbb2f4b63dd922a18ad8938688d50253bb72fbd6cbf466841516829683)

# Alpha Hub — Open Market Data & Intelligence Archive

Field notes on emerging markets — **Perp DEXs**, **tokenized RWAs**, **macro liquidity**, and **prediction venues**. Live public data, plain language, zero paid promos.

| Channel | Handle / Link | Format |
| :--- | :--- | :--- |
| **YouTube** | [@alphahubdesk](https://youtube.com/@alphahubdesk) | Evergreen visual Shorts & deep explainers |
| **Telegram** | [@alphahubdesk](https://t.me/alphahubdesk) | Daily morning & evening briefs with charts |
| **Bluesky** | [@alphahubdesk.bsky.social](https://bsky.app/profile/alphahubdesk.bsky.social) | Live threads & data commentary |
| **Dev.to** | [@alphahubdesk](https://dev.to/alphahubdesk) | Code-first Python tutorials + video walkthroughs |
| **Lens v3** | `@signalmatrix` · `@whaleradar_hq` · `@ai_agents` · `@nexusprime` · `@alphaairdrops` | 5 distinct niche beats on `hey.xyz` |
| **Hub** | [alphahubdesk.github.io](https://alphahubdesk.github.io) | Official portal & directory |

---

## Latest Brief — Dispatch #007 (`2026-12-26`)

**Sticky Leverage vs Fast Flow** — Why two perpetual markets with identical Open Interest behave completely differently during a selloff.

- **45s Video Explainer:** [Watch on YouTube Shorts](https://youtube.com/shorts/44NgbucmSBY) · [Telegram](https://t.me/alphahubdesk/18)
- **OI / 24h Volume (Hyperliquid):** `HYPE 11.49x` · `LINK 10.17x` · `AVAX 6.62x` · `AAVE 6.52x` · `ETH 2.30x` · `BTC 1.02x`
- **Funding Divergence (APR):** `AVAX` flipped **`-12.15%`** while majors held near **`+10.95%`**
- **24h Protocol Fees:** `$55.14M (-14.7%)` — Tether `$16.90M`, Circle `$6.97M`, Polymarket US `$3.47M (+8.1%)`, Fragment `$2.65M (+11.4%)`, Ondo Yield Assets `$245.8K (+727.3% 1d)`
- **Stablecoins:** `$278.91B (+0.05% 7d)`
- **Archive:** [`dispatches/2026-12-26-007.json`](dispatches/2026-12-26-007.json)

---

<!-- LIVE:START -->
**Auto-updated:** `2026-12-26 20:15 UTC` via GitHub Actions · [Raw JSON](snapshots/latest.json) · [RSS Feed](feed.xml)

**Chain TVL:** Ethereum `$33.73B` · Base `$4.183B` · Solana `$4.098B` (Base leads Solana by `+85M`) · HL L1 `$2.35B`

| Perp | Mark | Funding APR | OI | 24h Vol | OI/Vol |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **HYPE** | `$69.69` | `+10.95%` | `$1,321.8M` | `$99.2M` | **`13.33x`** |
| **SOL** | `$60.14` | `+5.82%` | `$295.0M` | `$122.3M` | **`2.41x`** |
| **ETH** | `$1,575.48` | `+10.95%` | `$1,042.4M` | `$318.3M` | **`3.27x`** |
| **BTC** | `$49,361.00` | `+10.95%` | `$2,504.2M` | `$2,183.1M` | **`1.15x`** |

| Protocol | 7d Fee Chg | 24h Fees | 30d Fees |
| :--- | ---: | ---: | ---: |
| **Hyperliquid Spot Orderbook** | `+98.9%` | `$91,894` | `$2,923,385` |
| **Hyperliquid Outcomes** | `+31.4%` | `$9,156` | `$217,009` |
| **Hyperliquid Perps** | `-22.3%` | `$2,556,136` | `$108,937,774` |
| **Aster Perps** | `-48.4%` | `$100,801` | `$5,399,155` |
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

