#!/usr/bin/env python3
"""
Track public companies' Bitcoin & Ethereum treasuries (cost basis vs. live spot)
and compare against live Hyperliquid BTC perp open interest.

Zero API keys. Python 3.9+ standard library only.
License: MIT | Alpha Hub (https://alphahubdesk.github.io)
"""
import json
import urllib.request

UA = {"User-Agent": "alpha-hub-radar/1.0"}


def fetch_json(url: str, body: dict | None = None) -> dict | list:
    data = json.dumps(body).encode() if body is not None else None
    headers = {**UA, "Content-Type": "application/json"} if data else UA
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode())


def main() -> None:
    btc = fetch_json("https://api.coingecko.com/api/v3/companies/public_treasury/bitcoin")
    eth = fetch_json("https://api.coingecko.com/api/v3/companies/public_treasury/ethereum")
    hl = fetch_json("https://api.hyperliquid.xyz/info", {"type": "metaAndAssetCtxs"})

    btc_total = btc["total_holdings"]
    btc_val = btc["total_value_usd"]
    eth_val = eth["total_value_usd"]

    hl_btc_oi = 0.0
    for meta, ctx in zip(hl[0]["universe"], hl[1]):
        if meta["name"] == "BTC":
            hl_btc_oi = float(ctx["openInterest"]) * float(ctx["markPx"])
            break

    print(f"Public BTC Holdings : {btc_total:,.0f} BTC (${btc_val/1e9:.2f}B | {btc['market_cap_dominance']:.2f}% of 21M cap)")
    print(f"Public ETH Holdings : {eth['total_holdings']:,.0f} ETH (${eth_val/1e9:.2f}B)")
    print(f"Combined Spot Stack : ${(btc_val + eth_val)/1e9:.2f}B")
    print(f"Hyperliquid BTC OI  : ${hl_btc_oi/1e9:.2f}B\n")
    print(f"{'Ticker':<10} {'Company':<24} {'BTC':>9} {'Cost($B)':>9} {'Now($B)':>9} {'Gap':>9}")
    print("-" * 74)
    for c in btc["companies"][:5]:
        entry = c["total_entry_value_usd"]
        now = c["total_current_value_usd"]
        gap = f"{(now - entry) / entry * 100:+.1f}%" if entry > 0 else "n/a"
        cost = f"${entry/1e9:.2f}" if entry > 0 else "n/a"
        print(f"{c['symbol']:<10} {c['name'][:24]:<24} {c['total_holdings']:>9,.0f} {cost:>9} ${now/1e9:>8.2f} {gap:>9}")

    mstr_val = btc["companies"][0]["total_current_value_usd"]
    print(f"\nScale check: Strategy alone is {mstr_val / hl_btc_oi:.1f}x all open BTC futures on Hyperliquid.")


if __name__ == "__main__":
    main()
