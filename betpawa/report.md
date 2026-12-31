# BetPawa Ghana: odds and payout transparency. Full investigation report

Status: **FULL** (Phases 1-5 answered from a successful public-page capture; no login, no bets, no payments).
Prepared: 2026-12-31 (UTC). Target: `https://www.betpawa.com.gh` (Ghana).
Privacy: no session tokens, cookies, or personal identifiers are reproduced here. All headers/cookies/query secrets were redacted before the capture was committed.

## Executive summary

One 150-second headless-Chromium capture on a GitHub runner succeeded (run `53027671809`, HTTP 200, 259 requests, 132 response bodies, 16 DOM snapshots, 0 WebSocket frames; EV-C-001). All 156 captured files passed SHA-256 verification.

- **Odds are server-supplied, not computed or rounded in the browser.** Every one of the 64 unique displayed prices (78 price tokens) matches a double in two protobuf API responses exactly at two decimals (EV-C-002).
- **Margins are measurable and vary by product.** Five Championship `1X2 | Full Time` markets carry a 1.832%-2.124% overround, while `1X2 1UP` (early payout) carries 29.346%-40.112%, `1X2 2UP` 3.851%-4.316%, eFootball 1X2 14.659%-15.104%, basketball moneyline 4.167%-10.421%, and tennis match winner 6.783%-7.344% (EV-C-003). Server `winProbability` fields sum to 1.000 on the 1X2 markets and explain the "Win Probability" percentages seen earlier (EV-P-002).
- **The 1250%-bonus conflict stays resolved in favour of the operator's page, and the per-leg formula is now recovered.** EV-P-004 (official `/win-bonus` rules) supersedes the third-party "500% cap" claim in EV-P-003. The captured brand config contains a 1-60-leg `maxMultiplier` table reaching 13.5 at 60 legs (= 1250% bonus) with no 500% cap, plus the client-side `DynamicBonusCalculator` JS that blends selection prices, server probabilities and an EV-giveback budget (EV-C-004).
- **Seven third-party hosts receive request-level telemetry** (Google Tag Manager, GA4, Google Ads/DoubleClick, Sentry), including page URL/title, viewport, browser/user-agent fields, locale, release and login state; no account or payment data was sent (EV-C-005).
- **No odds movement was observed** in 16 byte-identical DOM snapshots over 159 s; no repeat odds poll and no WebSocket frames occurred on the homepage (EV-C-002).

Nothing in this evidence supports a conclusion of odds manipulation. Server-side price-setting inputs and settlement-time bonus recomputation remain outside what a public, no-login browser capture can observe.

## Evidence index

| ID | What it is | Method | Status | SHA-256 (prefix) |
| --- | --- | --- | --- | --- |
| EV-C-001 | Successful capture, run `53027671809`, `captures` branch commit `0a5762b`, 156/156 SHA-256 OK | GitHub Actions + `sha256sum -c` | PRIMARY | `cd7466cb…92fe` |
| EV-C-002 | Protobuf selection odds vs 16 DOM snapshots, price reconciliation and price series | Protobuf wire decode + `innerText` | PRIMARY | `2eb1a527…7100` |
| EV-C-003 | Implied probabilities and house margins for 26 priced markets / 18 events | Computed from captured doubles | DERIVED | `6c32d2cf…b586` |
| EV-C-004 | `bonusConfigurations` 1-60 leg cap table and v6 `DynamicBonusCalculator` JS | Captured JSON + JS bundle | PRIMARY | `6a27f50b…5387` |
| EV-C-005 | Third-party host and parameter inventory (12 requests, 7 hosts) | Captured `capture.har` / `hosts.json` | PRIMARY | `8270cf1d…37c0` |
| EV-P-001 | `betpawa.com.gh` homepage excerpts (earlier partial fetch) | `fetch_page` | PARTIAL, superseded by EV-C-002 | `493e3f0f…d920` |
| EV-P-002 | Event page, Millwall FC vs Wolverhampton Wanderers (earlier partial fetch) | `fetch_page` | PARTIAL, probabilities confirmed by EV-C-003 | `d46fc22d…b357` |
| EV-P-003 | Third-party review claiming a 500% Ghana bonus cap | Web search | Third-party, contradicted | `ab65b649…9249` |
| EV-P-004 | Operator's `/win-bonus` rules page (1250% at 60 legs, 1.20 min odds) | `fetch_page` | OFFICIAL, conflict resolution | `0b1d57df…bbe4` |
| EV-CAP-001 | Earlier `Explore-2` Actions runs `53016338781`, `53016461624`, `53018602087` | GitHub Actions | BLOCKED: billing | n/a |
| EV-CAP-002 | Earlier token write attempts on `Jey-Bills/web-capture-lab` | git / API | BLOCKED: HTTP 403 | n/a |

Full hashes are in `betpawa/evidence/SHA256SUMS.txt`. Raw bundles (HAR, 132 bodies, 16 snapshots, screenshots, their own `SHA256SUMS`) are on the `captures` branch under `runs/53027671809-1`; the excerpt files above are verbatim tool output and decoded analysis with their own hashes.

## Method and verification

1. `.github/workflows/web-capture-lab.yml` and `tools/web-capture/*` were recreated here from `Explore-2` (commits `5637987`, `4c8a2b5`). PR #1 merged them to `main` so Actions could index the workflow.
2. One `workflow_dispatch` of `web-capture-lab` with `target_url=https://www.betpawa.com.gh`, `capture_seconds=150` produced run `53027671809` (19:45:39-19:48:18 UTC). Chromium 161.0.8219.4 / Playwright 1.66.1, Africa/Accra, en-GB, 1366x900; single page load, no login, no betting interaction, no form submission.
3. `capture.py` wrote a redacted HAR with embedded response bodies, separate body files keyed by SHA-256, a response index (`responses.jsonl`), host summary (`hosts.json`), WebSocket frame log, and `document.body.innerText` snapshots every 10 s. The workflow generated `SHA256SUMS` and committed the run to the orphan `captures` branch.
4. The `captures` branch was cloned and `sha256sum -c SHA256SUMS` returned **156/156 OK, 0 FAILED**. Protobuf payloads were decoded from the wire format (field 4 double = decimal odds; field 10 = `winProbability` and `voidProbability`); JSON config and JS bundles were read directly.

## Phase 1: Odds transparency (API vs displayed). FULL

- Two first-party protobuf endpoints supply the homepage prices:
  - `GET /api/sportsbook/v4/events/lists/by-queries?q=...` (18,016 bytes, `97765ff6…10f9`): event/market/selection data including decimal odds (field 4 double) and `winProbability`/`voidProbability` (field 10 doubles).
  - `GET /api/sportsbook/v1/combo-cards/list` (4,616 bytes, `0acc4e11…68e`): popular match combos with combined and component decimal odds as doubles.
  - `GET /api/sportsbook/v4/categories/list/2` (10,998 bytes, `4c944b43…51b`): category/competition metadata.
- Example Millwall FC vs Wolverhampton Wanderers (`event 40201378`), verbatim DOM snapshot `snapshots/001.txt` matches the protobuf doubles exactly:

| Market | 1 | X | 2 | Sum 1/odds | Margin % |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1X2 / Full Time (`3743`) | 3.47 | 3.69 | 2.17 | 1.020017 | 2.002 |
| 1X2 1UP / Full Time (`28000810`) | 2.01 | 3.75 | 1.57 | 1.401122 | 40.112 |
| 1X2 2UP / Full Time (`28000850`) | 3.33 | 3.75 | 2.10 | 1.043157 | 4.316 |

- Reconciliation: 78 displayed price tokens (64 unique values) in `snapshots/001.txt`; **0 displayed values missing from the two protobuf responses**, exact at two decimals. The seven displayed combo prices (`3.41, 3.42, 3.56, 2.90, 4.59, 2.96, 2.90`) are exact doubles in `combo-cards/list`.
- **Finding:** displayed odds are pre-fetched server values rendered directly; there is no browser-side recomputation, conversion or extra rounding of prices on the homepage. This also resolves the earlier caveat in EV-P-001/EV-P-002 that missing numbers might be a text-conversion artifact (EV-C-002).

## Phase 2: Pre-fetched vs computed odds; implied probability and margin. FULL

Odds are pre-fetched (Phase 1). Implied probability per selection is `1/odds`; market margin (overround) is `sum(1/odds) - 1`. Full 26-row table in EV-C-003; summary by market type:

| Market type | Markets | Margin range (%) | Mean (%) |
| --- | ---: | ---: | ---: |
| 1X2 / Full Time (Championship, 5 events) | 5 | 1.832 - 2.124 | 1.992 |
| 1X2 / Full Time (eFootball, 4 events) | 4 | 14.659 - 15.104 | 14.877 |
| 1X2 1UP / Full Time (early payout, 5 events) | 5 | 29.346 - 40.112 | 35.554 |
| 1X2 2UP / Full Time (5 events) | 5 | 3.851 - 4.316 | 4.005 |
| Moneyline (basketball, 4 events) | 4 | 4.167 - 10.421 | 8.658 |
| Match Winner (tennis, 3 events) | 3 | 6.783 - 7.344 | 7.077 |

- Standard football 1X2 is priced close to a 2% overround, consistent across the five Championship fixtures. The very high `1X2 1UP` overround reflects the early-payout product (a goal leads to early settlement on "1" or "2" while "X" settles at full time), not a pricing error; it is visible in the raw selections and should be evaluated against that rule.
- The protobuf also carries `winProbability` (and `voidProbability = 0.0`) on 71 selections. For all five Championship 1X2 markets these probabilities sum to 1.000000 (fair, no-vig probabilities): Millwall 0.280845 / Draw 0.263772 / Wolves 0.455378, which round to the `28% / 26% / 46%` "Win Probability" block recorded earlier in EV-P-002. For the 1UP/2UP markets the same draw probability is reused while the 1/2 probabilities are specific to that market, and their sums exceed 1 (1.0185-1.3418). The displayed prices are not a simple `1/probability` transform of those probabilities; both fields are server-supplied (EV-C-003).

## Phase 3: Bet slip and payout math. FULL (1250% resolution intact)

Published rules (`EV-P-004`, operator's `/win-bonus` page, retained verbatim in evidence):
- Win Bonus is calculated per bet slip, multi-bets only (2+ legs), minimum 1.20 odds per selection, no minimum stake, all sports and betPawa Virtuals; bonus is added on top of normal winnings, up to **1250% at 60 legs**; the example is 100 GHS winnings + 50% bonus = 150 GHS total.

**Bonus-cap conflict: resolved (unchanged from the partial report).** EV-P-003 (third-party review, July 2026) claimed a 500% cap for Ghana; EV-P-004 (operator's own page) shows 1250% at 60 legs and no 500% cap. We keep the resolution in favour of the primary source. The captured configuration independently confirms it: `minMaxMultipliers` ends at `60:13.5` (13.5x total = 1250% bonus) and contains no 500% ceiling (EV-C-004). The full T&Cs were still not checked, so a separate contractual cap cannot be excluded.

Recovered client configuration (`GET /api/preference/v1/brand-component-data?language=en`, sha256 `37972946…60ba`):
- `bonusSchemeId`: `6afd963cf6bb0b5af0a36523`; `legBonus`: `null`.
- `houseEVToGiveBackToPunter`: `0.8`; `itemMarginReductionFactor`: `2`; `minItemMargin`: `1`; `maxItemMargin`: `1.2`; `minEligibleItemPrice`: `1.2`; `minimumHouseEV`: `0`; `proportionForCutPlus`: `0`.
- `minMaxMultipliers` (all `minMultiplier = 1`): 1:1, 2:1.02, 3:1.05, 4:1.08, 5:1.12, 6:1.16, 7:1.2, 8:1.25, 9:1.3, 10:1.35, 11:1.4, 12:1.45, 13:1.5, 14:1.55, 15:1.6, 16:1.7, 17:1.8, 18:1.9, 19:2, 20:2.1, 21:2.25, 22:2.35, 23:2.5, 24:2.7, 25:2.8, 26:3, 27:3.1, 28:3.25, 29:3.5, 30:4.5, 31:4.55, 32:4.6, 33:4.65, 34:4.75, 35:4.85, 36:4.95, 37:5, 38:5.25, 39:5.5, 40:6, 41:6.1, 42:6.2, 43:6.3, 44:6.4, 45:6.5, 46:6.75, 47:7, 48:7.25, 49:7.5, 50:7.95, 51:8.41, 52:8.86, 53:9.32, 54:9.77, 55:10.23, 56:10.68, 57:11.14, 58:11.59, 59:12.05, 60:13.5.

Client-side payout algorithm (`calculator-bundle-8b76a65fdc41eff2.js`, sha256 `7c073f55…859`; `com.betpawa.bonus.dynamic.v6.DynamicBonusCalculator`):
1. Filter legs with `price >= 1.20`; let `m` be the product of their prices.
2. For each leg compute `winProbabilityAdjustedForVoid = winProbability + voidProbability/price` (or `1/price` if absent), and let `L` be the product of its reciprocals. `b = 1 - 1/L` is the combined house EV from the server probabilities and prices.
3. Compute a per-leg reduced margin with `itemMarginReductionFactor = 2` clamped to `[1, 1.2]`; let `_` be the product. `P = max(0, min(b - (1 - 1/_) * 0.8, w))` where `w = (1 - 1/_) * 0.8` and the `minimumHouseEV = 0` floor applies.
4. `winBonusMultiplier = clamp(1 + P/m, minMultiplier[legs], maxMultiplier[legs])`, where the cap is looked up by leg count from `minMaxMultipliers`.
5. `winBonusAmount = round(stake × m × multiplier) - round(stake × m)`; `netWinBonusPercentage = winBonusAmount / (round(stake × m) - stake)`.

**Finding:** the bonus is computed in the browser from server-supplied prices, probabilities and the public brand configuration; it is not a fixed percentage per leg, which reconciles the operator page's "calculated per bet with no fixed tables" wording with the existence of a per-leg cap table. No bet was placed, so whether the server independently recomputes the bonus at settlement is not established (EV-C-004). Other displayed promotions (e.g. "50% Casino Cashback", EV-P-001) were not audited.

## Phase 4: Third-party data collection. FULL

259 requests to 8 hosts: 247 to `www.betpawa.com.gh` (7,829,726 bytes) and 12 to 7 third-party hosts:

| Host | Requests | Role |
| --- | ---: | --- |
| www.googletagmanager.com | 1 | GTM container `GTM-TWK49GS` (723,096 bytes) |
| analytics.google.com | 2 | GA4 `G-81NDDTKQDC` (`page_view`, `usp_view`) |
| googleads.g.doubleclick.net | 1 | Google Ads conversion `342114372` |
| www.google.com | 4 | Ads remarketing, CCM collect, 1p-user-list |
| stats.g.doubleclick.net | 1 | GA4/DoubleClick collect |
| ad.doubleclick.net | 1 | DoubleClick CCM collect |
| o318738.ingest.us.sentry.io | 2 | Sentry JS SDK 10.76.2 session envelopes (project `4509988594384896`) |

GA4 events transmit `cid`/`sid` pseudonymous IDs, page URL and title, screen resolution (`1366x900`), locale (`en-gb`), browser/OS/user-agent fingerprint fields (`uaa`, `uafvl`, `uap`), `ep.container_version` (`303`), `ep.bp_country` (`US` - runner IP geolocation, not the visitor's country), `ep.site_release` (`3.13.22`), `ep.site_theme` (`light`), `ep.site_language` (`en`), `ep.bp_projects` (`accountHelpSplit|passkeys|selfExclusionRedesign|statementsV2`), `ep.state` (`not-logged-in`), `ep.hidden` (`false`). Google Ads/DoubleClick receive conversion ID `342114372`, GTM ID, pseudonymous `auid`/`cid`, page URL/title, viewport and user-agent fields. `env.js` contains public client keys (Sentry DSN, Firebase config, Turnstile site key); no session tokens or personal identifiers were collected. Because no login occurred, no account identifiers, phone numbers or payment data were sent (EV-C-005).

## Phase 5: Odds movement during observation. FULL (homepage window)

- 16 `document.body.innerText` snapshots at t = 9, 19, ..., 159 s are byte-identical (single SHA-256, `5511` characters each; EV-C-002). All 78 displayed price tokens are unchanged.
- Only one odds request occurred (`events/lists/by-queries` at 19:45:40.644 Z) plus `combo-cards/list` at 19:45:40.679 Z; no repeat polls and `websocket-frames.jsonl` is empty.
- **Finding:** zero observed odds movement on the homepage during the 159 s observation window. Live sport and individual event pages were not opened, so push-based live price updates on those pages are not characterized here.

## What this evidence CANNOT show

- **Server-side price-setting inputs are out of reach.** The capture shows what the browser received; how BetPawa's pricing engine or its data providers set the base probabilities and prices cannot be seen from outside.
- **No conclusion about intentional manipulation is possible.** Measured margins and static prices are consistent with standard sportsbook overrounds and early-payout product pricing; intent is not observable.
- **Single snapshot of the homepage in one location.** The runner's GA4 country was `US`, so geo-specific pricing or availability for a Ghana visitor may differ. The earlier `betpawa.gh` DNS issue is resolved by using `www.betpawa.com.gh` throughout.
- **Settlement-time bonus recomputation is unverified** because no bet was placed. The recovered algorithm is the client-side preview calculator.
- **Full T&Cs and casino/cashback promotions were not audited.**

## Decisions

See `betpawa/decision-log.md` (D-01 to D-25).
