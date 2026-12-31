#!/usr/bin/env python3
"""
Compare USDC and total stablecoin supply across chains (Hyperliquid vs Solana,
Ethereum, Base, Arbitrum, and Tron) using free, zero-key DeFiLlama endpoints.

Run: python3 stablecoin_chain_share.py
"""
import json
import urllib.request

UA = {"User-Agent": "AlphaHub/1.0"}


def fetch_json(url: str) -> dict | list:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    chains = fetch_json("https://stablecoins.llama.fi/stablecoinchains")
    total_all = sum(float((c.get("totalCirculatingUSD") or {}).get("peggedUSD") or 0) for c in chains)
    top_chains = sorted(
        chains,
        key=lambda c: float((c.get("totalCirculatingUSD") or {}).get("peggedUSD") or 0),
        reverse=True,
    )[:6]

    print(f"GLOBAL STABLECOIN SUPPLY: ${total_all / 1e9:,.2f}B")
    for c in top_chains:
        val = float((c.get("totalCirculatingUSD") or {}).get("peggedUSD") or 0)
        print(f"  {c['name']:15s} ${val / 1e9:7.2f}B ({val / total_all * 100:5.1f}%)")

    assets = fetch_json("https://stablecoins.llama.fi/stablecoins?includePrices=true")["peggedAssets"]
    usdc = next(a for a in assets if a["symbol"] == "USDC")
    rows = []
    for chain, info in (usdc.get("chainCirculating") or {}).items():
        cur = float((info.get("current") or {}).get("peggedUSD") or 0)
        prev30 = float((info.get("circulatingPrevMonth") or {}).get("peggedUSD") or 0)
        if cur >= 1e9:
            rows.append((cur, chain, cur - prev30))
    rows.sort(reverse=True)
    mapped = sum(r[0] for r in rows)

    print(f"\nUSDC BY CHAIN (>=$1B, total shown: ${mapped / 1e9:,.2f}B)")
    for cur, chain, d30 in rows:
        print(f"  {chain:15s} ${cur / 1e9:6.2f}B ({cur / mapped * 100:5.1f}%)  30d: {d30 / 1e6:+8.1f}M")

    by_chain = {chain: cur for cur, chain, _ in rows}
    sol, hl = by_chain.get("Solana", 0.0), by_chain.get("Hyperliquid L1", 0.0)
    if sol and hl:
        gap = (sol - hl) / 1e6
        print(f"\nGAP CHECK: Hyperliquid L1 is {hl / sol * 100:.1f}% of Solana USDC (${gap:,.1f}M apart)")


if __name__ == "__main__":
    main()
