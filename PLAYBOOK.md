# Alpha Hub — Final Master Operating Playbook (`v3.4` · 2-SESSION SUSTAINABLE · LOCKED)

> **PERMANENT CONSTITUTION — READ FIRST BEFORE EVERY RUN.**
> This file is the single source of truth for **all 10 Alpha Hub accounts**.
> Never skip the Pre-Flight Gates. Never change cadence or drift back to spam without updating this file.
> If any request harms reach, triggers spam filters, or violates quality, **push back honestly with data.**

**Version:** `v3.4 (2-SESSION SUSTAINABLE · OPTION B + TELEGRAM TEMPLATE LOCKED)` · **Locked:** `2027-01-01 UTC`  
**Brand:** `Alpha Hub` · **Handle:** `alphahubdesk` · **Hub:** `https://alphahubdesk.github.io`  
**Budget:** `$0` · **Timezone Anchor:** Afghanistan Time (`AFT = UTC+4:30`; US Winter `PST = UTC-8 / EST = UTC-5`). *Shift all AFT slots ~1 hour earlier during US Daylight Saving Time (Mar–Nov).*

---

## 1. Exact 2-Session Sustainable Daily Schedule (`LOCKED 2027-01-01` · Anti-Burnout)

> **Why `v3.4` locks 2 fixed sessions/day (`1` post/platform/day · `2` rotating Lens/day):**
> Live audit on `2027-01-01` proved that high-volume blasting hurts both humans and reach: **591 Lens posts produced 62 followers (`1` follower per `9.5` posts; last `50` root posts got only `9` reactions and `1` comment)**, while real outbound comments (`@ai_agents` on Lens, `@lumoscore` on Bluesky) immediately produced real followers back. External 2025–2026 data also confirms up to **90% of engagement accumulates over 24–30 hours** (posting `2×/day` on Telegram causes mutes; `2×/day` on YouTube cannibalizes views).
> **Only 3 hard safety laws never bend:** **(1) No duplicates**, **(2) `>= 180 min` gap between any two Lens posts**, and **(3) YouTube API only after `12:30 PM AFT` (`08:00 UTC`) + Dev.to Tue/Wed/Thu code tutorials only.** Every session accepts **`±2 hours` human flexibility** so missing a strict minute never breaks the routine.

| Session | Target AFT (Winter) | UTC Equivalent | Exact Platform Cadence (`1` Post/Channel/Day) | Safety / Notes |
| :--- | :--- | :--- | :--- | :--- |
| *(Reset)* | **12:30 PM** | `08:00 UTC` | *(YouTube API Quota Reset)* | Never call YouTube API before `12:30 PM AFT` |
| **1 · Golden Afternoon** | **04:30 – 05:30 PM** | `12:00 – 13:00 UTC` | **Telegram** (`1` post, locked HTML template) · **YouTube Short** (`1` uploaded, scheduled **`00:30 AM AFT / 20:00 UTC`** US evening peak — or `public` immediately if late) · **Dev.to** (`1` code tutorial **Tue/Wed/Thu ONLY**; `0` other days) · **Lens** (`1` rotating account + `1` open-feed real comment) | Global EU afternoon + US East Coast morning overlap. Verify `oEmbed 200`, `embeddable: true`, `publicStatsViewable: true` & 1st comment on prior live Short |
| **2 · Engagement Evening** | **08:00 – 09:00 PM** | `15:30 – 16:30 UTC` | **Bluesky** (`1` post, Option B chart, no link in hook + `1` self-reply archive link + `2–3` real zero-link peer replies) · **Lens** (`1` rotating account + `1` open-feed real comment, **`>= 3.5h`** after Session 1) · **1× Daily Comment Sweep** | Peak EU evening + US midday chronological Bluesky window. Only check comments once/day here |
| *(Auto)* | **12:30 AM** | `20:00 UTC` | *(YouTube Auto-Publishes Scheduled Short Public)* | Zero late-night wakeups; lands in US prime evening |
| **Auto (24/7)** | Auto | 24/7 | **GitHub `alpha-hub-radar`** | Live JSON snapshots + Actions updates + tutorial `/scripts` starter kit |

### Calm 2-Per-Day Lens Rotation Rule (`2/day` Total · Replaces Heavy `5/day`)
- The 5 Lens accounts (`@whaleradar_hq`, `@nexusprime`, `@signalmatrix`, `@ai_agents`, `@alphaairdrops`) rotate **automatically by Least-Recently-Posted timestamp** in `state/last_runs.json` (cross-checked with live Lens GraphQL).
- **Session 1 posts `1` account** and **Session 2 posts `1` account** (`>= 180 min` apart — naturally **`3.5h` apart**).
- Every account publishes **`~2–3` high-signal Option B posts/week** (`14` total/week across all 5), **ALWAYS paired with `1` real open-feed comment (`rules.required == []`)** — cutting spam risk and doubling real conversation quality.
- **Bio Lock (Never Mix Topics):** `@whaleradar_hq` = stablecoin/treasury supply audits · `@nexusprime` = NY Fed SOFR/Treasury/RWA macro · `@signalmatrix` = perp funding/OI/BTC mempool · `@ai_agents` = zero-key APIs/MCP/agent benchmarks · `@alphaairdrops` = real-fee venue audits/phishing warnings.

### 90-Day Anti-Burnout Review Rule (`LOCKED 2027-01-01`)
- **Do NOT judge the project or check dashboards multiple times a day.** Full growth review happens **once per week (`1×/week`)**, with formal stay/pivot evaluation at **Day 90** (not Day 7).
- **Optional low-stress side track:** As bandwidth allows inside this lighter routine, test `1–2` high-value crypto research/tool bounties (`USDC`) using `Alpha Hub` as a live portfolio — never sacrificing sleep or consistency.

---

## 2. Why Every Rule Exists (Real 2025–2026 Platform Evidence)

| Platform | Why We Enforce This Cap / Rule | Our Live Baseline (`2026-12-27`) |
| :--- | :--- | :--- |
| **YouTube Shorts** | No numerical quota penalty, **BUT** rushed low-retention uploads kill the cold seed test (`Viewed vs. Swiped Away`) and mass-produced templates trigger spam policy. **60% evergreen mechanics / 40% live market anomalies.** | `0` subs · **2 Shorts → 54 real views** (`#001`: 40, `#002`: 14 in 4h) |
| **Dev.to** | Daily thin/news posts trigger automated spam velocity + reader flags & tank feed trust. **Strict cap: 2–3 code-first tutorials/week (Tue–Thu).** | Code tutorial: **31 views** · News recaps: **`0, 0, 10`** |
| **Bluesky** | Blocks are **public** (`app.bsky.graph.block`) & independent Labelers flag broadcast-only bots. **Mandatory 3:1 rule (3 real replies per 1 post).** Links do not hurt reach in chronological feeds. | `3` followers · `@algotradingdaisy` **replied in 7 min** to a real comment |
| **Telegram** | Every non-silent message rings the user's phone. `>1–3` posts/day triggers **notification fatigue → permanent mutes & unsubscribes**. Use silent push for any extra update. | `3` members · retention home base (not cold discovery) |
| **Lens v3 (×5)** | Public on-chain timestamps expose coordinated clusters posting together. Niche graph (~tens of thousands of active wallets vs Bluesky's ~3–3.5M DAU). Strict **3-hour stagger + bio isolation + real replies**. | `60` total followers / `562` posts · **`0` reactions on `#008`** |
| **GitHub** | Stars come from **runnable utility linked from tutorials**, not raw JSON dumps. | `0` stars · `5` unique visitors (14d) · Actions 2/2 green |

---

## 3. Production Standards (Non-Negotiable Quality Spec)

### YouTube Shorts (`@alphahubdesk`)
- **Length:** `30–45s` sweet spot (vertical `1080×1920`, H.264/AAC, `30fps`, `-14 LUFS` audio).
- **Hook (`0–3s`):** Start immediately with a contrarian question or surprise gap — **ZERO logos, ZERO "hey guys" intro**.
- **Pacing:** New visual beat / animation / number shift **every `5–7s`**. Clean payoff or seamless **loop** at end.
- **Title:** `<= 60` chars, everyday curiosity + keyword + `#Shorts`. **Banned jargon in titles:** `OI/Vol`, `SOFR`, `APR`, `TVL`, `Perps`.
- **Thumbnail:** `1280×720` with the ENTIRE mobile poster locked inside **`x=438..842, y=0..630`**. Apply/re-apply via `YOUTUBE_UPDATE_THUMBNAIL` **ONLY AFTER `uploadStatus === "processed"`**, then download & visually verify **`sardefault.jpg` (`405×720`)**!
- **Required API Status Fields (Scheduled Upload at `13:00 AFT`):** `privacyStatus: "private"`, `publishAt: "<YYYY-MM-DD>T13:00:00Z"` (`17:30 AFT` / `08:00 AM EST`), `embeddable: true`, `publicStatsViewable: true`, `selfDeclaredMadeForKids: false`, `categoryId: "27"`, `defaultLanguage: "en"`, `defaultAudioLanguage: "en"` *(use `"public"` directly only if uploading at/after `17:30 AFT`)*.
- **Post-Upload:** Immediately add to 1 of the 5 public playlists + verify `sardefault.jpg` **after** `processed`. Once YouTube auto-publishes at **`17:30 AFT`** (check during **`17:30–18:30 AFT`** / Telegram run), post 1 engagement comment linking the matching Dev.to tutorial/Hub + verify public `oEmbed` returns `200`.

### Dev.to (`@alphahubdesk`)
- Search-intent title solving one clear developer problem; 2–3 sentence problem/outcome intro.
- Exact **4 tags**: 2 broad (`python`, `api`, `tutorial`) + 2 niche (`defi`, `data`, `finance`).
- Custom `1000×420` cover, runnable stdlib-only code + live output block, embedded `{% youtube <id> %}` separated by blank lines & `---`, gentle CTA (Star GitHub / watch YouTube / join Telegram).

### Telegram (`@alphahubdesk`)
- Obsidian/gold chart card with subtle `@alphahubdesk` watermark (for **forward chains**).
- Clean mobile whitespace, short lines, **ZERO raw URLs in caption**, sleek **`inline_keyboard` buttons** only.
- **NEVER auto-pin posts** (`2026-12-31` operator rule): do NOT call `pinChatMessage` automatically; leave channel posts unpinned so the pinned banner never covers the top of posters on mobile. Only pin when the operator explicitly asks.


### Telegram Glass Inline Button Standard (Permanently Locked `2026-12-31`)
- **Flush-Width With Cover:** Always attach a **`1200×900` (4:3)** Option B photo so the message bubble fills full mobile width and every button row sits **100% flush** with the cover edges (zero horizontal overhang).
- **Zero-Clipping Grid:** Use **`1 + 2 + 1`** or **`1 + 2`** (never 3 buttons in one row). Keep half-row button labels **≤ 12 characters** (e.g. `Python Guide`, `GitHub Code`) so text never collides with the top-right `↗` link icon.
- **Glass Harmony:** Keep Telegram's default translucent glass style (harmonizes with obsidian/gold channel aesthetic); use Telegram Bot API `style` (`primary`/`success`/`danger`) only if explicitly requested.

### Bluesky (`@alphahubdesk.bsky.social`)
- Post 1 (Hook): Pure insight/question, **no raw URLs**, natural niche keywords for Custom Feeds.
- Post 2: Supporting proof + rich link card (Dev.to tutorial or YouTube Short).
- **3 genuine peer replies/day** to active builders/analysts (zero spam links in replies!).

### Lens v3 (ALL 5 Accounts — `hey.xyz`)
- TRUE native `ImageMetadata` (`3.0.0.json`) via Grove `contentUri` with bespoke `1200×900` card.
- Zero copy-paste across accounts, zero unsolicited `@tags`, minimum 3-hour gap between posts, bio-locked scope, and `2+` real peer comments/account/week.

---


### 3B. Locked Brand Design System — Option B (`v3.3` · PERMANENTLY LOCKED · NEVER CHANGE)
> **Operator Sign-Off (`2026-12-30`):** Both the **Option B Modern Geometric Poster System** AND the **exact Telegram HTML Text Template** below are **100% permanently locked across ALL Alpha Hub platforms** (`Telegram`, `Lens ×5`, `Bluesky`, `Dev.to covers`, `YouTube Shorts & mobile thumbnails`). **Do NOT change fonts, layout structure, or template without explicit operator approval.**

- **Rendering Engine (Mandatory):** **Headless Chromium HTML/CSS/SVG at 2× Retina (`deviceScaleFactor: 2`)** — crisp vector-sharp typography, subtle radial ambient obsidian lighting, hairline glass borders, zero text overlaps. *(Raw ImageMagick `Liberation Sans` text layouts are retired.)*
- **Locked Option B 3-Font Pairing (Modern Stripe/Linear Fintech Standard):**
  1. **Display Headlines & Hero Metrics:** **`Space Grotesk`** *(weights `500/600/700`, tight tracking `-0.035em`)*
  2. **UI Labels / Subtitles / Body:** **`Inter`** *(weights `400/500/600/700`)*
  3. **Tickers / Data Tables / Sources / Dates:** **`JetBrains Mono`** *(with `font-variant-numeric: tabular-nums`)*
- **The 5 Unbreakable Alpha Hub Brand Rules (ALL Platforms):**
  1. **`60-30-10` Color Law:** `60%` deep velvet obsidian (`#07090E`) · `30%` warm ivory (`#F7F4EC` / slate `#8E9AAF`) · `10%` **champagne gold (`#EAB839`)**. Semantic accents ONLY: coral `#F05D5E` for losses/risk, ice-blue `#56B4E9` for secondary comparisons. Never rainbow palettes.
  2. **30% Less Text, 2× Bigger Hero Stat:** Readable in **1.5 seconds on a phone** without pinching or zooming.
  3. **Direct Inline Data Labeling:** Numbers and names sit directly on bars/lines — zero detached legends.
  4. **Permanent Alpha Hub Signature Seal:** Thin top champagne-gold bar, eyebrow + date pill, and bottom-right **`[A] @alphahubdesk`** seal on every graphic.
  5. **Luxury Breathing Room & Hairline Depth:** Rounded `14–22px` cards, `1px solid rgba(255,255,255,0.08)` borders, generous outer padding.

- **Exact LOCKED Telegram HTML Text Template (`v3.3` · NEVER CHANGE):**
  - **BANNED:** Fake copy-paste Unicode "fancy fonts" (break search/SEO, render as `□□□` boxes, fail accessibility, look spammy).
  - **Mandatory Exact Structure (keep hyphens/minus inside `<code>` so numbers never split lines; put date on clean line 2 so `2026` never orphans):**
```html
<b>ALPHA HUB</b>  ·  <i>Evening Brief</i>
<i>{Month Day, Year} · {Desk Title}</i>

<blockquote><b>{Hero Stat}</b> {1-sentence contrarian takeaway with key metric in bold.}</blockquote>

▸ <b>{Label 1}</b>  <code>{Metric}</code> · <code>{Delta}</code>
▸ <b>{Label 2}</b>  <code>{Metric}</code> {short context}
▸ <b>{Label 3}</b>  {short context} <code>{Metric A}</code> vs <code>{Metric B}</code>
▸ <b>{Label 4}</b>  <code>{Metric}</code> {short context}

<blockquote expandable><i>Data &amp; Verification</i>
{Sources, live timestamp, and extra context tucked cleanly here.}</blockquote>

<i>Tap below for the 40s breakdown or zero-key script.</i>
```
  - Always attach sleek `inline_keyboard` buttons (zero raw URLs in caption!).

- **Cross-Platform Consistency (ALL Loops):**
  - **Lens (`×5`):** `1200×900` @ 2× Retina (`2400×1800`) **Option B** card + native `ImageMetadata 3.0.0` + clean scannable bullets (no Unicode fancy fonts).
  - **Bluesky:** **Option B** chart blob (no link in hook) + 3 real replies/day.
  - **Dev.to:** `1000×420` @ 2× Retina **Option B** cover + clean Python tutorial.
  - **YouTube Shorts:** `1080×1920` frames + `1280×720` thumbnail (`405×720` center safe zone) built in **Option B**.


- **Daily Visual Variety Rule (Locked — NEVER 7 Random Fonts/Themes!):**
  - **What NEVER changes (instant 0.5-second brand recognition):** The **Option B 3-font pairing** (`Space Grotesk` + `Inter` + `JetBrains Mono`), deep velvet obsidian `#07090E`, top champagne-gold accent bar, and bottom-right **`[A] @alphahubdesk`** seal. *(Do NOT rotate 7 different fonts or palettes by weekday — inconsistent aesthetics destroy brand memory and trust.)*
  - **What rotates smartly to keep every post fresh:**
    - **Chart layout** matches the story (alternating: *side-by-side VS duel*, *clean SVG trend/area curve*, *proportional treemap/market-share blocks*, *ranked leaderboard with 1 giant hero stat*).
    - **One secondary topic accent** alongside signature champagne gold `#EAB839`: ice-blue `#56B4E9` for AI/speed/infra · emerald `#34D399` for growth/inflows/profit · soft coral `#F05D5E` for losses/risk/outflows.

## 4. Pre-Flight Hard Gate Checklist (ALL 8 Must Pass)

1. [ ] Slot matches the **24-hour AFT table** above (min `3h` between Lens accounts; YouTube after `12:30 PM AFT`).
2. [ ] Dev.to post is a **real runnable code tutorial** (Tue–Thu only — NO news recaps).
3. [ ] YouTube hook/title is **plain everyday curiosity** (zero insider jargon, no logo intro).
4. [ ] Every number & timestamp pulled **live from public APIs** (zero fabricated stats).
5. [ ] All graphics **visually inspected** (`0` overlaps; Shorts poster inside `405×720` center).
6. [ ] Telegram caption has **zero raw URLs** + sleek `inline_keyboard` buttons + **NOT auto-pinned**.
7. [ ] Bluesky/Lens plan includes **real human replies** (never broadcast-only).
8. [ ] YouTube video confirmed `processed`, `sardefault.jpg` verified visually, `oEmbed: 200`, `embeddable: true`, `publicStatsViewable: true`, `selfDeclaredMadeForKids: false`, playlist attached.

---

## 5. 30 / 60 / 90-Day Objective Decision Gates

| Checkpoint | Target KPIs | Mandatory Action If Missed |
| :--- | :--- | :--- |
| **Day 30** (`2027-01-26`) | YouTube: `25–30` Shorts, `2,000+` total views, top 2 hook styles identified · Dev.to: `8–12` code tutorials, `300+` views · Bluesky: `60+` real replies, `15+` followers · Lens: organic reactions/comments > 0 | **Any Lens account with `< 10` total organic reactions/comments over 30 days automatically drops from daily to 2×/week (or 1×/week archive).** Double down on winning YouTube hook format. |
| **Day 60** (`2027-02-25`) | YouTube: `2–4` long-form deep explainers linked via *Related Video* from top Shorts · GitHub: `/scripts` starter kit + first stars · Telegram: `25–50+` organic members via funnel | Cut any zero-return format; batch top 2 performers. |
| **Day 90** (`2027-03-27`) | Compounding search + Shorts traffic, active Bluesky peer network + 1 curated Starter Pack, repeat Dev.to readership | Build sponsor-ready media kit / optional newsletter once recurring audience is proven. |

---

## 6. One-Time Manual Phone Actions (Operator Only)

- [ ] **YouTube:** Replace green `A` avatar with [Alpha Hub gold logo](https://api.grove.storage/807483f30056671fdbbb2bfd09292335f354b3d9308735ac7a3fd3c05a9cde74), delete empty grey draft, pin comment on `#002`.
- [ ] **Bluesky:** Verify handle `alphahubdesk.github.io` in Settings → Handle.
- [ ] **Telegram:** Enable linked Discussion Group for member comments.
- [ ] **Lens (`hey.xyz`):** Add `· Part of Alpha Hub` to each of the 5 account bios.

---

## 7. Engagement, Strategic Commenting & Safe Follow Policy (`v2.1` — NO Auto-Reply Bots, NO Follow/Unfollow Churn)

### A. Why Automated Bots & Follow/Unfollow Churn Are STRICTLY BANNED
- **NO auto-reply bots:** High risk of YouTube/Dev.to key flags, Bluesky public blocks/labelers, permanent on-chain Lens spam marks, and embarrassing replies to trolls/scammers. **Every reply is human-approved/handled during check-ins.**
- **NO follow/unfollow churn ("follow X, unfollow if no follow-back"):** Explicitly penalized in 2025–2026 across ALL networks:
  - **YouTube:** *Engagement Manipulation* policy → sub purges, demonetization, or **permanent channel termination**.
  - **Bluesky:** Rolling write-budget rate limits + community spam labelers.
  - **Dev.to:** Shadowban from feeds/tags or account termination.
  - **Lens v3 (×5):** Every follow/unfollow is an **on-chain transaction** — churn loops permanently stain wallets as Sybil/bot clusters.

### B. Comment Reply SLA (Comments On OUR Posts)
- **Active check-in window (`20:00–21:00 AFT` Session 2, once/day):** Never leave a real human comment unanswered past **24 hours** (no need to obsessively refresh dashboards all day).
- **Quality standard:** Natural, warm, specific to the commenter's point, add **1 concrete number or helpful follow-up question**. **Zero copy-paste, zero unsolicited links.**

### C. Strategic Value-Commenting Under Respected / Big Accounts (Highest-ROI Organic Growth)
- **Golden SLA Window:** Comment within **15–30 minutes** of a target account posting (early thoughtful comments lock into top visibility slots).
- **What wins:** One sharp live data point, a concise TL;DR/timestamp summary (YouTube), a cleaner edge-case code fix (Dev.to), or a respectful counterpoint (Bluesky/Lens).
- **What is banned:** *"Great post!"*, *"Nice!"*, promo links, or copy-paste templates.
- **Daily / Weekly Safe Caps:**
  - **Bluesky:** `3–5` thoughtful replies/day under real crypto/macro/quant builders.
  - **YouTube:** `2–3` helpful comments/day under newly uploaded finance/crypto videos (manual from phone).
  - **Dev.to:** `1–2` technical peer comments/week under trending Python/API posts.
  - **Lens v3 (×5):** `2+` real niche comments per account per week inside each account's exact bio.

### D. Safe Organic Follow Policy (Quality Over Churn)
- **Max genuine follows:** **2–3 relevant accounts/platform/day** (only creators whose content you genuinely read or reply to).
- **Zero forced unfollow loops.** Clean up only truly inactive/spam accounts manually every few months (never in bulk batches).

---

## 8. Rare, Institutional-Grade Content Formula & 2-Session Live-Slot Gate (`v3.4`)

### A. Strict Live-Clock Execution Gate (`NO SLOT = NO POST`)
1. Fetch **real live UTC time** (e.g., from HTTP `Date` header or system UTC clock) and convert to **Afghanistan Time (`AFT = UTC+4:30`)**.
2. Read **`PLAYBOOK.md`** AND **`state/last_runs.json`** (plus cross-check the target account's latest live post timestamp to guarantee **zero duplicates**).
3. **Human-First Slot Matching Window (`±2 HOURS`, NO Robotic Rejections):** A scheduled slot is **DUE** if:
   - Current AFT time is within **`-120 min` to `+120 min`** (`±2 hours`) of that slot's target time, **AND**
   - That slot has **NOT** already executed on the same calendar date in `state/last_runs.json` (or live API).
   - **Dev.to** is ONLY due on **Tuesday, Wednesday, or Thursday** (Session 1 Golden Afternoon, `16:30–17:30 AFT`, flexible `±2h`).
   - **Lens** enforces the **hard `>= 180 min` (3-hour)** gap from the most recent post on *any* other Alpha Hub Lens account, and always selects the **least-recently-posted account** among all 5.
   - **YouTube** is NEVER attempted before **`12:30 PM AFT` (`08:00 UTC`)**. In Session 1 (**`16:30–17:30 AFT`**), upload & schedule for **`00:30 AM AFT` (`20:00 UTC`)** US evening peak (`private` + `publishAt`); if running late past `19:30 UTC`, publish **`public`** directly (and run the 1st-comment + `oEmbed` check for any newly auto-published Short!).
   - **Catch-Up Rule:** If **multiple non-Lens slots** are inside `±2h` (e.g., operator checks in at `17:30` when Dev.to `18:00` and Telegram `18:30` are both unposted), execute them cleanly together in one helpful run — **never punish a real human for being 1–2 hours early or late!**
4. **If NO slot is currently eligible (either already posted today, outside ALL `±2h` windows, or waiting on Lens 3h gap / YouTube 12:30 PM reset):**
   - **STOP IMMEDIATELY — publish ZERO posts.**
   - Run the mandatory 0-to-100 comment sweep (reply directly to clearly genuine, respectful human comments; hold sensitive/ambiguous ones for approval).
   - Tell the user plainly: *"الان وقت هیچ پستی نیست"* + exact **next upcoming slot & remaining time in AFT** (plus if waiting on the 3h Lens gap, state the exact minute it unlocks).

### B. The "1-in-10,000" Rare Editorial Standard (Never Generic, Never Bot-Like)
Every single post, video, chart, or tutorial must combine ALL 4 layers — if it lacks any layer, **rewrite before publishing**:
1. **The Contrarian Hook:** Open with one surprising truth that overturns what 99% of people assume (backed instantly by real numbers — zero hype, zero clickbait lies).
2. **Cross-Dataset Synthesis (What makes Alpha Hub rare!):** Never echo a single price chart or headline. Combine **at least 2 independent public data sources** nobody else puts side-by-side (e.g., *NY Fed SOFR × DeFiLlama stablecoin fees*, *Hyperliquid OI/Vol × Bitcoin mempool fees*, *Polymarket volume × perp DEX revenue*).
3. **Editorial Visual Craft:** Bespoke **obsidian (`#05070B`) / warm gold (`#F5C542`) / ivory (`#F8F6F0`)** typography-led data graphic — visually inspected before upload (`0` text collisions, `0` clipping, `405×720` center safe zone on YouTube Shorts, `@alphahubdesk` subtle watermark).
4. **Plain-English Clarity + Reproducibility:** A curious 16-year-old understands the takeaway in 10 seconds, while a senior quant can verify every number directly from the public API link or Python snippet. Zero filler, zero AI clichés (*"In today's fast-paced world…"* / *"Let's dive in!"* strictly banned).

### C. State Logging After Every Completed Slot
- Update **`state/last_runs.json`** on GitHub with the exact UTC timestamp, date (`AFT`), slot key, and live published URL.
- Clean up ALL `/tmp` and `./.tmp_*` temporary files so the workspace remains 100% spotless.

### D. Mandatory Every-Run All-Platform Comment Sweep (`v3.1`)
- **On EVERY single run (whether a post slot is due OR not due):** sweep incoming comments/replies/mentions across **ALL reachable accounts** — Bluesky notifications, ALL Dev.to articles, recent posts on ALL 5 Lens accounts, and YouTube comments (whenever quota is open after `12:30 PM AFT`; Telegram once Discussion Group is enabled).
- **Authorized Direct Reply (Operator-Triggered Runs Only, `v2.5`):** During a live chat run triggered by the operator, reply **directly** to clearly genuine, respectful, non-spam human comments (concise, natural, topic-specific — zero links unless asked). **HOLD & ASK** for anything controversial, sensitive, scam/phishing, troll, or ambiguous. *(Still NO unattended hourly auto-reply cron bots!)*
- Always report unanswered human comments clearly with ready-to-approve natural draft replies.

*Sources verified `2026-12-27`: YouTube Shorts retention/loop/no-quota-penalty/Finance RPM & optimal EST/UTC windows; DEV.to spam-velocity/tag/SEO/reading-hour benchmarks; Bluesky AT Protocol public blocks/labelers/3:1 replies/Custom Feeds/Starter Packs & peak times; Lens Chain vs Bluesky/Farcaster active wallet scale & on-chain Sybil detection; Telegram push-fatigue/silent-message/forward-chain & optimal check-in windows.*

> **Gateway Lens v3 Update (2026-12-28):** `/api/lens/post` ignores `commentOn` — NEVER send Lens replies there. Use **`/api/lens/action`** instead (supports `feed`, `notifications`, `comment`, `repost`, `follow`, `unfollow`, and `delete-post`), and still verify `commentOn` via GraphQL after posting any reply.
