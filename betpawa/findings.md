# BetPawa (Ghana) odds and payout transparency: running findings

Scope: public pages only. No login, no bets. Session tokens, cookies, and personal identifiers are redacted and never copied here.

## Step 0: evidence pipeline (checkpoint)

- Built `.github/workflows/web-capture-lab.yml` (workflow_dispatch) and `tools/web-capture/` (Playwright capture, curl fallback, sanitizer).
- Sandbox cannot reach `www.betpawa.gh` (HTTP 000). The capture therefore must run on a GitHub runner.
- Local checks: sanitizer test on a synthetic HAR (no secret strings left in output); curl fallback against a local page.
- Status: pipeline committed. The real capture has not run yet.

## Step 0 result: BLOCKED. No evidence captured. Phases 1-5 not run.

- Capture attempts: workflow `web-capture-lab` dispatched on `main` (run 53016338781, then retry run 53016461624) with target `https://www.betpawa.gh`, 150 s window.
- Both runs ended `failure` in about 2 seconds with no runner assigned and zero steps. Browser capture and curl fallback never started.
- The failure is repository-wide, not specific to this workflow. Every Actions run on `Jey-Bills/Explore-2` since 13:27 UTC today has failed the same way, including CI, PR title, CodeQL, Scorecard, and Triage labels. Those runs predate the pipeline. The token cannot read Actions settings or billing (HTTP 403), so the cause cannot be confirmed from here.
- Sandbox fallback is also impossible: `www.betpawa.gh` has no DNS record from the sandbox and returns HTTP 000 to curl. The curl bundle scrape therefore cannot run locally.
- No captured data exists. Nothing in this file is a finding about BetPawa.
- To unblock: enable Actions and check runner or minutes availability for this private repo, or supply a browser-exported HAR plus page HTML and scripts with SHA-256 hashes.

## Autonomy run: partial results (checkpoint)

- Capture re-dispatched (run 53018602087): failed, no runner. Exact reason from the check annotation: account payments failed or spending limit needs increasing. Billing block, needs the account owner.
- Partial path: betpawa.com.gh homepage and one event page fetched. Market labels and promo terms captured (EV-P-001, EV-P-002). Displayed prices are NOT in the retrieved text.
- Odds, implied probability sums, and margins: NOT computed. No prices were available. Margin table in report.md is intentionally empty.
- Conflict noted (EV-P-003 vs EV-P-001): Win Bonus shown as 1250% on the site; a third-party review says Ghana is capped at 500%. Unresolved.
- Phases 1, 2, 5: not answered. Phases 3, 4: partial.
- Full report: reports/betpawa/report.md and report.pdf (built offline with reportlab). Decision log: reports/betpawa/decision-log.md.

## Checkpoint: capture move blocked (no new evidence)

- Actions budget was exhausted (per account budget). Public `Jey-Bills/web-capture-lab` is now public, but the sandbox token has no write access to it (HTTP 403 on push and on the contents API).
- Needs one of: grant the token write access to `Jey-Bills/web-capture-lab`, or push the prepared files (`.github/workflows/web-capture-lab.yml`, `tools/web-capture/capture.py`, `tools/web-capture/curl_scrape.py`, `tools/web-capture/README.md`) to its `main`. Then the capture can be dispatched there.
- No capture has run. Phases 1, 2, 4, 5 remain unanswered. Phase 3 and the bonus-cap conflict remain as in report.md.

## Final status of this run

- Phase 3 (published rules) and the bonus-cap conflict: resolved from the operator's page (EV-P-004). The per-leg formula is not published.
- Phases 1, 2, 4, 5: not answered. Capture blocked by access controls; odds prices absent from fetchable text.
- Report: reports/betpawa/report.md and report.pdf (PDF built offline with reportlab).

## Final status: capture succeeded, Phases 1-5 answered (2026-12-31 19:48 UTC)

The pipeline was moved to `Jey-Bills/lab-cases` (this repo) as instructed. The workflow
`web-capture-lab` was merged to `main` via PR #1 so GitHub's Actions workflow index could
see it (a repository setting change via PATCH returned HTTP 403), then one capture of
`https://www.betpawa.com.gh` was dispatched: run `53027671809`, 150 s window, no login,
no bets. It succeeded; the `captures` branch commit `0a5762b928c7e9bf63654cc3654872032a2408ba`
contains `runs/53027671809-1` with 156 files, all SHA-256 verified (EV-C-001).

- **Phase 1 (FULL).** All 64 unique displayed prices (78 tokens) in the DOM snapshot match
  exactly, to two decimals, the doubles in two server protobuf responses
  (`events/lists/by-queries`, `combo-cards/list`). No browser-side price computation or
  extra rounding is observed (EV-C-002).
- **Phase 2 (FULL).** Implied probabilities and margins computed for 26 priced markets
  across 18 events. Standard football `1X2 | Full Time` overround 1.832%-2.124% across
  five Championship games; `1X2 1UP` 29.346%-40.112%; `1X2 2UP` 3.851%-4.316%;
  eFootball 1X2 14.659%-15.104%; basketball moneyline 4.167%-10.421%; tennis match
  winner 6.783%-7.344%. Server-supplied `winProbability` values sum to 1.000 for the
  1X2 markets and explain the event-page percentages in EV-P-002 (EV-C-003).
- **Phase 3 (FULL, resolved bonus conflict preserved).** EV-P-004 remains the primary
  source for the 1250% at 60 legs / 1.20 minimum odds rules and the resolution of the
  500% claim in EV-P-003. The capture adds the client configuration
  (`brand-component-data`) with the complete 1-60 leg `maxMultiplier` table (13.5 at
  60 legs = 1250%; no 500% cap) and the v6 `DynamicBonusCalculator` JS algorithm
  showing browser-side bonus computation from prices, server probabilities and EV
  giveback parameters (EV-C-004).
- **Phase 4 (FULL).** 259 requests, 8 hosts: 1 first-party, 7 third-party (Google
  Tag Manager GTM-TWK49GS, GA4 G-81NDDTKQDC, Google Ads 342114372, DoubleClick,
  Sentry 4509988594384896). GA4 receives page URL/title, viewport, locale,
  user-agent fields, release/theme/language/feature flags and login state; no account
  or payment data was sent because no login occurred (EV-C-005).
- **Phase 5 (FULL for the observed window).** 16 innerText snapshots over 159 s are
  byte-identical; no repeated odds request and no WebSocket frames. Zero observed odds
  movement on the homepage in this window. Live/event pages were not observed.

Caveats: server-side price-setting inputs are not observable; no bet was placed, so
server-side bonus recomputation at settlement is unverified; the runner's detected
country was US (GA4 `ep.bp_country`), so geolocation-specific behaviour may differ
from a Ghana visitor. Full write-up: `betpawa/report.md` and `betpawa/report.pdf`.
