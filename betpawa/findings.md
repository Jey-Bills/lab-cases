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
