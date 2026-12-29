"""
Alpha Hub — Live Debt vs. Global Exports Checker (Zero API Keys, Stdlib Only)
Run: python3 debt_vs_exports.py
Sources: U.S. Fiscal Data Treasury API, World Bank API, CoinGecko, DeFiLlama
"""
import json
import urllib.request

UA = {"User-Agent": "AlphaHubDesk/1.0"}


def get_json(url: str):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode())


def treasury_debt(lte_date: str | None = None):
    base = "https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/debt_to_penny"
    flt = f"&filter=record_date:lte:{lte_date}" if lte_date else ""
    row = get_json(f"{base}?sort=-record_date&page[size]=1{flt}")["data"][0]
    return row["record_date"], float(row["tot_pub_debt_out_amt"]) / 1e12


def treasury_avg_rate(eq_date: str | None = None):
    base = "https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/avg_interest_rates"
    url = f"{base}?filter=record_date:eq:{eq_date}&page[size]=25" if eq_date else f"{base}?sort=-record_date&page[size]=25"
    rows = get_json(url)["data"]
    for row in rows:
        if "Total Interest-bearing Debt" in row.get("security_desc", ""):
            return row["record_date"], float(row["avg_interest_rate_amt"])
    return None, None


def main():
    d_now, debt_now = treasury_debt()
    d_1y, debt_1y = treasury_debt("2025-12-24")
    d_5y, debt_5y = treasury_debt("2021-12-24")
    r_now_dt, rate_now = treasury_avg_rate()
    _, rate_2021 = treasury_avg_rate("2021-12-31")

    wb = get_json("https://api.worldbank.org/v2/country/WLD/indicator/TX.VAL.MRCH.CD.WT?format=json&per_page=1")[1][0]
    exports_yr, exports_t = wb["date"], float(wb["value"]) / 1e12

    btc = get_json("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&include_market_cap=true")["bitcoin"]
    btc_t = btc["usd_market_cap"] / 1e12

    stables = get_json("https://stablecoins.llama.fi/stablecoins?includePrices=true")["peggedAssets"]
    stables_b = sum((s.get("circulating") or {}).get("peggedUSD") or 0 for s in stables) / 1e9

    print(f"U.S. National Debt ({d_now}):       ${debt_now:.3f}T")
    print(f"  vs 1Y ago ({d_1y}):               +${debt_now - debt_1y:.3f}T (+${(debt_now - debt_1y)*1000/365:.2f}B/day)")
    print(f"  vs 5Y ago ({d_5y}):               +${debt_now - debt_5y:.3f}T (+{(debt_now/debt_5y - 1)*100:.1f}%)")
    print(f"Avg Interest Rate ({r_now_dt}):       {rate_now:.3f}% (vs {rate_2021:.3f}% in Dec 2021 = {rate_now/rate_2021:.2f}x)")
    print(f"Est. Annual Run-Rate Interest:       ~${debt_now * (rate_now/100):.2f}T/yr")
    print(f"World Goods Exports ({exports_yr}):          ${exports_t:.3f}T -> Debt is {debt_now/exports_t:.2f}x global exports")
    print(f"Bitcoin Market Cap:                  ${btc_t*1000:.1f}B ({debt_now/btc_t:.1f}x smaller than U.S. debt)")
    print(f"Total Stablecoins (DeFiLlama):       ${stables_b:.2f}B")


if __name__ == "__main__":
    main()
