# Alpha Hub — Master Growth Playbook (`v1.0` · Permanent Source of Truth)

> **MANDATORY RULE FOR ALL FUTURE SESSIONS & AUTOMATIONS:**
> **Read this file FIRST before drafting, rendering, or publishing anything.**
> Never drift back to daily news-ticker spam. Never bypass the Hard Gates below.
> If a request contradicts this playbook or hurts growth, **say no honestly and explain why with data.**

**Last Updated:** `2026-12-27 UTC`  
**Brand:** `Alpha Hub` · Handle: `alphahubdesk` · Hub: `https://alphahubdesk.github.io`  
**Budget:** `$0` · Operator Constraint: Mobile-first, solo operator, Afghanistan (`AFT = UTC+4:30`)

---

## 1. Honest Diagnosis — Baseline Reality (`2026-12-27`)

| Platform | Scale / Reality (External 2025–2026 Data) | Our Live Baseline | Verdict |
| :--- | :--- | :--- | :--- |
| **YouTube Shorts** (`@alphahubdesk`) | Billions of users; cold-start friendly; Finance Shorts RPM `$0.10–$0.45`/1K views (top-of-funnel for higher-value assets) | `0` subs · **2 videos → 54 real views** (`#001`: 40, `#002`: 14 in 4h) | **#1 Growth Engine (60% effort)** |
| **Dev.to** (`@alphahubdesk`) | High Google domain authority; tag-based feeds reward code tutorials & early engagement | Code tutorial `#007`: **31 views** · News recaps: **`0, 0, 10` views** | **#2 SEO Engine (20% effort)** |
| **Bluesky** (`@alphahubdesk.bsky.social`) | ~40–47M registered / **~3–3.5M DAU**; chronological + Custom Feeds + Starter Packs; links don't hurt reach | `3` followers · `51` posts · **`@algotradingdaisy` replied in 7 min** to a real value comment; broadcasts got `0–1` likes | **Relationship Engine (10% effort)** |
| **Telegram** (`@alphahubdesk`) | No global discovery algorithm; grows via **external funnels + forward chains + Telegram Search** | `3` members · no Discussion Group yet | **Retention Home Base (5% effort)** |
| **GitHub** (`alpha-hub-radar`) | Stars come from **runnable utility & docs linked from tutorials**, not raw JSON dumps | `0` stars · `5` unique visitors (14d) · Actions 2/2 green | **Proof & Funnel Hub** |
| **Lens v3** (`hey.xyz`, 5 accounts) | Niche crypto-native Web3 graph (**tens of thousands of active wallets** — orders of magnitude smaller than Bluesky/YouTube) | `60` total followers across **`562` posts** · **`0` reactions on all 5 `#008` posts** | **Low-Frequency Niche Presence (5% effort)** |

### Core Truth (Stop Ignoring This)
- **The niche itself IS strong:** *"How money, markets & crypto actually work — backed by live free public data."* High trust, evergreen, strong future monetization ceiling.
- **Our past mistake was PACKAGING:** Treating it like a **daily ticker/news bot** (*"SUI -20%, Fragment +118%"*). News dies in 2 hours and competes with 10,000 automated bots. **Timeless questions, visual explanations, and copy-paste Python tools** compound for years.

---

## 2. Hard Rules & Explicit Pushbacks (Where We Say NO)

1. **NO daily market-news recaps on Dev.to.** Proven failure (`0, 0, 10` vs `31` views on code tutorial). **Dev.to = runnable code tutorials ONLY.**
2. **NO daily simultaneous blasts across all 5 Lens accounts.** Firing 5 near-simultaneous data cards onto a tiny Web3 graph looks like a bot farm (`562` posts → `0` reactions on `#008`). **Keep all 5 accounts, drop to 2 posts/account/week + real replies!**
3. **NO insider jargon in YouTube titles or hooks.** Banned in titles: `OI/Vol`, `SOFR`, `APR`, `TVL`, `Perps`. Use plain human curiosity (*"Why Two Markets Crash Differently"*, *"Who Actually Makes the Most Money in Crypto?"*).
4. **NO ugly raw URLs or cramped lines in Telegram captions.** Clean mobile spacing + **`inline_keyboard` buttons** ONLY.
5. **NO uploading YouTube Shorts thumbnails before `uploadStatus === "processed"`.** YouTube drops `shortsAspectRatio` (`sardefault.jpg`, `405×720`) if applied too early — always apply/re-apply *after* processing succeeds, and visually verify `sardefault.jpg`.
6. **NO leaving `embeddable` or `publicStatsViewable` out of `PUT /videos?part=status`.** Always pass `embeddable: true, publicStatsViewable: true, selfDeclaredMadeForKids: false` explicitly.
7. **NO auto-upload spam loops on YouTube.** Daily API quota resets at **`00:00 PT` (`12:30 AFT` winter / `11:30 AFT` summer)**. Always check `videoCount` / `oEmbed` before any upload; max **1** clean attempt per video.

---

## 3. Channel-by-Channel Standard Operating Playbook

### A. YouTube Shorts (`@alphahubdesk`) — **60% Energy**
- **Cadence:** **3–5 Shorts/week** (consistency beats daily spam).
- **Content Split:** **60% Evergreen Money/Crypto Mechanics** + **40% Live Market Anomalies** (explained simply).
- **Script Architecture (Sweet Spot: `30–45s`):**
  - `0–3s` **Hook (NO logo, NO intro):** Contrarian statement or mystery gap.
  - Every `5–7s` **Visual Change:** Motion graphic, number pop, highlight, sound cue.
  - Ending **Loop / Payoff:** Final line resolves the hook cleanly or flows back to frame 1.
- **Packaging:**
  - Title `<= 60` chars, keyword + curiosity, `#Shorts`.
  - **Thumbnail:** `1280×720` with the ENTIRE mobile poster locked inside **`x=438..842, y=0..630`** (`405×720` center safe zone). Visually inspect live `i.ytimg.com/vi/<id>/sardefault.jpg`.
  - Category `27` (Education), `defaultLanguage: "en"`, `defaultAudioLanguage: "en"`, `selfDeclaredMadeForKids: false`, `embeddable: true`, `publicStatsViewable: true`.
  - Add to 1 of the 5 public playlists + post 1 engagement comment with Python guide link.
- **Long-Term Bridge:** Once 8–10 Shorts prove top hooks, turn the #1 winner into a 5–8 min long-form explainer and link via YouTube's *Related Video* feature.

### B. Dev.to (`@alphahubdesk`) — **20% Energy**
- **Cadence:** **1–2 articles/week** — **strictly actionable tutorials** (*"Fetch X in 40 Lines of Python"*, *"Build Y with Zero API Keys"*).
- **SEO & Formatting:**
  - Search-intent title (what a developer actually types into Google).
  - First 2–3 sentences clearly state the problem & exact outcome.
  - Exact 4 tags: **2 broad** (`python`, `api`, `tutorial`, `webdev`) + **2 niche** (`defi`, `data`, `finance`, `automation`).
  - Custom `1000×420` cover image, runnable stdlib-only snippet, live output block, embedded `{% youtube <videoId> %}` with blank lines + `---`.
  - Gentle CTA at bottom: Star `alpha-hub-radar`, watch YouTube, join Telegram.

### C. Bluesky (`@alphahubdesk.bsky.social`) — **10% Energy**
- **3:1 Rule (Non-Negotiable):** For every **1** original post/thread, write **3 genuine, data-backed replies** to real builders/analysts in the niche (zero spam links in replies!).
- **Discovery:** Include natural niche keywords so **Custom Feeds** pick up posts. No raw links in Post 1 of a thread.
- **Trust Upgrades (One-Time Phone Actions):**
  - Verify custom domain handle → **`@alphahubdesk.github.io`** (Settings → Handle → I have my own domain).
  - Pin the strongest explainer thread or YouTube Short.
  - At ~20+ real peers engaged, publish 1 **Starter Pack** (*"Open Crypto & Macro Data Builders"*).

### D. Telegram (`@alphahubdesk`) — **5% Energy**
- **Role:** **Retention home base**, NOT cold discovery. Do not panic about member count early.
- **Cadence:** Max **1 crisp daily brief** (or 1 visual brief + 1 weekly poll) — clean whitespace, **zero raw URLs**, sleek **`inline_keyboard` buttons**, `@alphahubdesk` watermark on shareable charts to enable **forward chains**.
- **Search & Community (One-Time Phone Actions):**
  - Keep keyword-rich channel description (*Perp DEXs, Stablecoins, Macro Rates, Python Data*).
  - Enable a **Discussion Group** so members can comment.

### E. GitHub (`alphahubdesk/alpha-hub-radar`) — **Proof & Funnel Hub**
- Keep automated live JSON updates running cleanly.
- Every Dev.to tutorial links here (and adds a tiny standalone script under `/scripts` when useful) so developers have a concrete reason to **⭐ Star** the repo.
- Every `README.md` top banner points to the latest flagship YouTube Short + Tutorial + Hub.

### F. Lens v3 (`hey.xyz` — ALL 5 Accounts Kept) — **5% Energy**
- **Strict Anti-Spam Cadence:** **Max 2 posts per account per week** (staggered across Mon–Fri — **never** all 5 blasting at once!).
- **Strict Bio Alignment & Peer Rule:** Each account posts **only** inside its exact bio niche, with **1 native `ImageMetadata` graphic** + **at least 2 real comments on actual Lens creators per week**:
  - `@signalmatrix` → Perp funding dispersion, OI/Vol, Bitcoin mempool (Tue & Fri)
  - `@whaleradar_hq` → Canonical stablecoin supply, treasury/contract audits (Mon & Thu)
  - `@ai_agents` → Zero-key data APIs, MCP/agent SDK benchmarks, Python/TS tooling (Tue & Fri)
  - `@nexusprime` → NY Fed SOFR, U.S. Treasury yields, tokenized RWAs (Mon & Thu)
  - `@alphaairdrops` → Real-fee venue audits, honest unconfirmed/phishing warnings (Wed & Sat)
- **One-Time Phone Action (`hey.xyz` Settings):** Append `· Part of Alpha Hub` to each of the 5 bios so readers connect the brand.

---

## 4. Pre-Flight Hard Gate Checklist (Must Pass ALL 7 Before Publishing)

1. [ ] Does this follow the **exact channel cadence & anti-spam cap** in Section 3?
2. [ ] Is the hook/title **jargon-free and curiosity-driven** (tested for a curious beginner)?
3. [ ] Are **every single number & timestamp** pulled live from public APIs (zero invented stats)?
4. [ ] Are **ALL graphics visually inspected** (zero overlaps, `405×720` center safe zone on YouTube Shorts)?
5. [ ] Does Telegram have **zero raw URLs** and sleek `inline_keyboard` buttons?
6. [ ] Does Bluesky/Lens include **real human replies** (not broadcast-only)?
7. [ ] On YouTube: applied **`sardefault.jpg` *after* `processed`**, `embeddable: true`, `publicStatsViewable: true`, `selfDeclaredMadeForKids: false`, playlist attached, `oEmbed` returns `200`?

---

## 5. 30 / 60 / 90-Day Decision Gates (Objective, Zero Emotion)

| Milestone | Target Signal | If Missed — Required Action |
| :--- | :--- | :--- |
| **Day 30** (`2027-01-26`) | YouTube: `15+` Shorts, `1,000+` total views, identify top 2 hook styles · Dev.to: `6+` code tutorials, `200+` views · Bluesky: `15+` real replies, `10+` followers · Lens: any organic replies/reactions | Double down on winning YouTube hook format. **If any Lens account has `< 10` total organic reactions/comments across 30 days despite peer replies, drop it to 1×/week archive mode.** |
| **Day 60** (`2027-02-25`) | YouTube: 1–2 long-form videos linked from top Shorts · GitHub: runnable `/scripts` starter kit + first stars · Telegram: `15–30+` organic members via funnel | Cut any zero-return format completely; batch-produce the top 2 formats. |
| **Day 90** (`2027-03-27`) | Measurable compounding search/Shorts views, recurring developer/reader community, first Starter Pack live | Evaluate newsletter / sponsor-ready media kit once consistent organic audience exists. |

---

## 6. Pending One-Time Manual Phone Actions (Operator Only)

- [ ] **YouTube:** Replace green `A` avatar with [Alpha Hub gold logo](https://api.grove.storage/807483f30056671fdbbb2bfd09292335f354b3d9308735ac7a3fd3c05a9cde74), delete empty grey draft, pin comment on `#002`.
- [ ] **Bluesky:** Verify handle `alphahubdesk.github.io` in Settings → Handle.
- [ ] **Telegram:** Enable a linked Discussion Group for comments.
- [ ] **Lens (`hey.xyz`):** Add `· Part of Alpha Hub` to each of the 5 account bios.

*Sources verified 2026-12-27: YouTube Shorts retention/loop/3–5wk & Finance RPM benchmarks, DEV.to tag/SEO/first-hour algorithm guides, Bluesky AT Protocol 3:1 reply/Custom Feeds/Starter Pack guides & DAU reports, Lens Chain/Hey.xyz vs Farcaster/Bluesky 2025–2026 activity data, Telegram forward-chain & GitHub open-data funnel research.*
