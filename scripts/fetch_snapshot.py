#!/usr/bin/env python3
"""Alpha Hub automated live radar fetcher (zero external dependencies).

Pulls public data from:
  - DeFiLlama Fees API (https://api.llama.fi)
  - DeFiLlama Chain TVL API (https://api.llama.fi/v2/chains)
  - Hyperliquid Info API (https://api.hyperliquid.xyz/info)

Updates:
  - snapshots/latest.json
  - snapshots/YYYY-MM-DD-HH.json
  - README.md between <!-- LIVE:START --> and <!-- LIVE:END -->
  - feed.xml (RSS 2.0)
"""
from __future__ import annotations

import json
import os
import re
import urllib.request
from datetime import datetime, timezone
from xml.sax.saxutils import escape

UA = {"User-Agent": "AlphaHubRadar/1.0 (+https://alphahubdesk.github.io)"}

FEE_SLUGS = {
    "hyperliquid_spot_orderbook": "hyperliquid-spot-orderbook",
    "hyperliquid_outcomes": "hyperliquid-outcomes",
    "hyperliquid_perps": "hyperliquid-perps",
    "aster_perps": "aster-perps",
    "lighter_perps": "lighter-perps",
    "edgex_v2": "edgex-v2",
    "ondo_global_markets": "ondo-global-markets",
}

CHAINS = ["Ethereum", "Base", "Solana", "BSC", "Hyperliquid L1", "Arbitrum"]
PERPS = ["BTC", "ETH", "SOL", "HYPE"]


def get_json(url: str, data: dict | None = None, timeout: int = 25):
    headers = dict(UA)
    body = None
    if data is not None:
        headers["Content-Type"] = "application/json"
        body = json.dumps(data).encode("utf-8")
    req = urllib.request.Request(url, data=body, headers=headers, method="POST" if data else "GET")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def main() -> None:
    now = datetime.now(timezone.utc)
    ts_iso = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    ts_label = now.strftime("%Y-%m-%d %H:%M UTC")
    snap_name = now.strftime("%Y-%m-%d-%H") + ".json"

    # 1. DeFiLlama Fees overview
    fees_raw = get_json("https://api.llama.fi/overview/fees?excludeTotalDataChart=true&excludeTotalDataChartBreakdown=true")
    by_slug = {p.get("slug"): p for p in fees_raw.get("protocols", []) if p.get("slug")}
    fees = {}
    for key, slug in FEE_SLUGS.items():
        p = by_slug.get(slug)
        if not p:
            continue
        fees[key] = {
            "name": p.get("name"),
            "fees_24h": round(float(p.get("total24h") or 0), 2),
            "fees_7d": round(float(p.get("total7d") or 0), 2),
            "fees_30d": round(float(p.get("total30d") or 0), 2),
            "change_1d_pct": p.get("change_1d"),
            "change_7d_pct": p.get("change_7d"),
        }

    # 2. DeFiLlama Chain TVL
    chains_raw = get_json("https://api.llama.fi/v2/chains")
    chain_tvl = {}
    for c in chains_raw:
        nm = c.get("name")
        if nm in CHAINS:
            chain_tvl[nm] = round(float(c.get("tvl") or 0) / 1e9, 3)

    # 3. Hyperliquid Perps (metaAndAssetCtxs)
    hl = get_json("https://api.hyperliquid.xyz/info", data={"type": "metaAndAssetCtxs"})
    universe, ctxs = hl[0]["universe"], hl[1]
    perps = {}
    for meta, ctx in zip(universe, ctxs):
        sym = meta.get("name")
        if sym in PERPS:
            mark = float(ctx.get("markPx") or 0)
            oi_coins = float(ctx.get("openInterest") or 0)
            vol_24h = float(ctx.get("dayNtlVlm") or 0)
            funding_hr = float(ctx.get("funding") or 0)
            oi_usd = oi_coins * mark
            perps[sym] = {
                "mark": round(mark, 4),
                "funding_apr_pct": round(funding_hr * 24 * 365 * 100, 2),
                "oi_usd_m": round(oi_usd / 1e6, 2),
                "vol_24h_usd_m": round(vol_24h / 1e6, 2),
                "oi_to_vol": round(oi_usd / vol_24h, 2) if vol_24h > 0 else 0.0,
            }

    payload = {
        "source": "Alpha Hub Automated Radar",
        "timestamp_utc": ts_iso,
        "defillama_fees": fees,
        "chain_tvl_usd_b": chain_tvl,
        "hyperliquid_perps": perps,
        "disclaimer": "Data only, not financial advice.",
    }

    os.makedirs("snapshots", exist_ok=True)
    for out_path in ("snapshots/latest.json", os.path.join("snapshots", snap_name)):
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)
            f.write("\n")

    # 4. Update README.md auto-radar block between markers
    base_tvl = chain_tvl.get("Base", 0)
    sol_tvl = chain_tvl.get("Solana", 0)
    gap_m = round((base_tvl - sol_tvl) * 1000)
    lead = f"Base leads Solana by `+{gap_m}M`" if gap_m >= 0 else f"Solana leads Base by `+{abs(gap_m)}M`"

    perp_rows = []
    for sym in ("HYPE", "SOL", "ETH", "BTC"):
        m = perps.get(sym)
        if not m:
            continue
        perp_rows.append(
            f"| **{sym}** | `${m['mark']:,.2f}` | `{m['funding_apr_pct']:+.2f}%` | `${m['oi_usd_m']:,.1f}M` | `${m['vol_24h_usd_m']:,.1f}M` | **`{m['oi_to_vol']:.2f}x`** |"
        )

    fee_rows = []
    for key in FEE_SLUGS:
        fp = fees.get(key)
        if not fp:
            continue
        c7 = fp.get("change_7d_pct")
        c7_s = f"`{float(c7):+.1f}%`" if c7 is not None else "n/a"
        fee_rows.append(
            f"| **{fp.get('name') or key}** | {c7_s} | `${fp['fees_24h']:,.0f}` | `${fp['fees_30d']:,.0f}` |"
        )

    live_md = (
        "<!-- LIVE:START -->\n"
        f"**Auto-updated:** `{ts_label}` via GitHub Actions · [Raw JSON](snapshots/latest.json) · [RSS Feed](feed.xml)\n\n"
        f"**Chain TVL:** Ethereum `${chain_tvl.get('Ethereum', 0):.2f}B` · Base `${base_tvl:.3f}B` · Solana `${sol_tvl:.3f}B` ({lead}) · HL L1 `${chain_tvl.get('Hyperliquid L1', 0):.2f}B`\n\n"
        "| Perp | Mark | Funding APR | OI | 24h Vol | OI/Vol |\n"
        "| :--- | ---: | ---: | ---: | ---: | ---: |\n"
        + "\n".join(perp_rows)
        + "\n\n| Protocol | 7d Fee Chg | 24h Fees | 30d Fees |\n"
        "| :--- | ---: | ---: | ---: |\n"
        + "\n".join(fee_rows)
        + "\n<!-- LIVE:END -->"
    )

    if os.path.exists("README.md"):
        with open("README.md", "r", encoding="utf-8") as f:
            readme = f.read()
        if "<!-- LIVE:START -->" in readme and "<!-- LIVE:END -->" in readme:
            readme = re.sub(r"<!-- LIVE:START -->.*?<!-- LIVE:END -->", live_md, readme, flags=re.S)
            with open("README.md", "w", encoding="utf-8") as f:
                f.write(readme)

    # 5. Build clean RSS 2.0 feed.xml from latest 20 snapshots
    snaps = sorted([s for s in os.listdir("snapshots") if s.endswith(".json") and s != "latest.json"], reverse=True)[:20]
    rss_items = []
    for sn in snaps:
        sp = os.path.join("snapshots", sn)
        try:
            with open(sp, "r", encoding="utf-8") as f:
                sd = json.load(f)
        except Exception:
            continue
        p = sd.get("hyperliquid_perps", {})
        parts = []
        for sym in ("BTC", "ETH", "SOL", "HYPE"):
            if sym in p:
                m = p[sym]
                parts.append(f"{sym} {m['funding_apr_pct']:+.2f}% APR (OI/Vol {m['oi_to_vol']:.2f}x)")
        summary = " | ".join(parts)
        pub_dt = datetime.strptime(sd["timestamp_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        rfc = pub_dt.strftime("%a, %d %b %Y %H:%M:%S +0000")
        link = f"https://github.com/alphahubdesk/alpha-hub-radar/blob/main/snapshots/{sn}"
        title = f"Alpha Hub Auto Radar — {sd['timestamp_utc']}"
        rss_items.append(
            f"    <item>\n"
            f"      <title>{escape(title)}</title>\n"
            f"      <link>{escape(link)}</link>\n"
            f"      <guid isPermaLink=\"true\">{escape(link)}</guid>\n"
            f"      <pubDate>{rfc}</pubDate>\n"
            f"      <description>{escape(summary)}</description>\n"
            f"    </item>"
        )

    rss = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0">\n'
        "  <channel>\n"
        "    <title>Alpha Hub — Live On-Chain Radar</title>\n"
        "    <link>https://alphahubdesk.github.io</link>\n"
        "    <description>Twice-daily open JSON snapshots of DeFiLlama fees, chain TVL &amp; Hyperliquid funding/OI ratios.</description>\n"
        "    <language>en</language>\n"
        + "\n".join(rss_items)
        + "\n  </channel>\n"
        "</rss>\n"
    )
    with open("feed.xml", "w", encoding="utf-8") as f:
        f.write(rss)
    print(f"OK: updated snapshots/{snap_name}, latest.json, README.md, feed.xml")


if __name__ == "__main__":
    main()
