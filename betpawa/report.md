# BetPawa Ghana: odds and payout transparency. Partial investigation report

Status: **PARTIAL.** The bonus terms are now answered from the operator's own page. The odds phases are still blocked.
Prepared: 2026-12-31 (UTC). Scope: public pages only. No login, no bets, no payments.
Privacy: no session tokens, cookies, or personal identifiers were collected or are reproduced here.

## Executive summary

The one question we can now answer is the Win Bonus rule. BetPawa's own Ghana Win Bonus page says the bonus is calculated per bet slip, reaches 1250% at 60 legs, and needs at least 1.20 odds per selection. A third-party review's "500% cap" claim is not supported by that page, so we treat the conflict as resolved in favour of the operator's page. The formula per leg is not published, so the exact payout cannot be recomputed from public material.

The rest of the investigation is still blocked. Automated browser capture could not run. The GitHub Actions budget is exhausted on the private repo, and the sandbox token cannot write to the public `web-capture-lab` repo. Public page text from the fetch tool contains market names and rules but no price values. So we cannot compare API and displayed odds, compute implied probabilities or margins, map the bet-slip calculation in the bundles, list third-party data flows, or measure odds movement.

Nothing in this report supports a conclusion about odds manipulation.

## Evidence index

| Evidence ID | What it is | Retrieved (UTC) | Method | Status | SHA-256 (prefix) |
| --- | --- | --- | --- | --- | --- |
| EV-P-001 | betpawa.com.gh homepage excerpts | 2026-12-31 ~18:41 | fetch_page (rendered text) | PARTIAL, no prices | `493e3f0f…d920` |
| EV-P-002 | Event page, Millwall vs Wolverhampton | 2026-12-31 ~18:42 | fetch_page | PARTIAL, no prices | `d46fc22d…b357` |
| EV-P-003 | Third-party review of the Ghana Win Bonus | 2026-12-31 ~18:43 | web search snippet | third-party, contradicted by EV-P-004 | `ab65b649…9249` |
| EV-P-004 | Operator's Win Bonus rules page (betpawa.com.gh/win-bonus) | 2026-12-31 ~19:12 | fetch_page | official, rules summary | `0b1d57df…bbe4` |
| EV-CAP-001 | Failed browser capture attempts (Explore-2 Actions, runs 53016338781, 53016461624, 53018602087) | 2026-12-31 18:23–18:40 | GitHub Actions | BLOCKED: spending budget | n/a |
| EV-CAP-002 | Write attempts to Jey-Bills/web-capture-lab | 2026-12-31 ~18:50–19:05 | git push, contents API | BLOCKED: token has no write access (HTTP 403) | n/a |

Hashes are for the excerpt files in `reports/betpawa/evidence/`, listed in `SHA256SUMS.txt`. The excerpts are verbatim copies of tool output, not raw HTML. Domain note: the requested host `betpawa.gh` has no DNS record for either the sandbox or the fetch tool, so all page evidence comes from `betpawa.com.gh`, which the site and search results identify as the Ghana site. The retrieval times are approximate.

## Findings by phase

### Phase 1: Odds transparency (API vs displayed). NOT ANSWERED

- The API response was not captured, and the displayed prices are not in the retrieved text. A comparison is not possible, so we cannot say whether displayed numbers are rounded or truncated.
- What we can state: pages show market names and selection labels ("1X2 | Full Time", "1 / X / 2", "Over 2.5", "1X", "Yes/No") with no numbers beside them (EV-P-001, EV-P-002).
- Caveat: the fetch tool's text converter may drop numbers in price elements. We cannot confirm that from here.

### Phase 2: Pre-fetched vs computed odds; implied probability and margin. NOT ANSWERED

- Whether odds are pre-fetched or computed in the browser: not determined. The bundle that would show this was not retrieved.
- Implied probability sums and house margin: not computed, because no displayed odds exist in our evidence.
- The event page shows a "Win Probability" block (EV-P-002). We don't map its percentages to outcomes, because the text order is ambiguous, and we don't sum them, since they are not odds.

**Margin table (Phase 2). Intentionally empty.**

| Market | Selections | Displayed odds | Sum of 1/odds | Margin (%) | Evidence |
| --- | --- | --- | --- | --- | --- |
| 1X2 full time (Millwall vs Wolverhampton) | 1 / X / 2 | not captured | not computed | not computed | EV-P-002 |
| Over/Under 2.5 | Over / Under | not captured | not computed | not computed | EV-P-001 |
| Both Teams To Score | Yes / No | not captured | not computed | not computed | EV-P-001 |
| Double chance | 1X / 12 / X2 | not captured | not computed | not computed | EV-P-002 |
| Any further market | n/a | not captured | not computed | not computed | n/a |

The margin formula is sum(1/odds) minus 1 across the selections of one market. It's here so the table can be filled once prices exist. We haven't filled it with numbers, because none were captured.

### Phase 3: Bet slip and payout math. PARTIALLY ANSWERED (published rules only)

What the operator publishes (EV-P-004):
- The Win Bonus is "calculated per bet with no fixed tables" and "calculated on each bet slip". The bonus grows with the number of legs, up to 1250% at 60 legs.
- Eligibility: multi-bets only (2+ legs), minimum 1.20 odds per selection, no minimum stake, all sports and markets.
- Payout: the bonus is added on top of normal winnings. The page's example: a slip that wins 100 GHS with a 50% bonus pays 150 GHS.
- The page says the bonus percentage and value are shown as you build the slip.

What is not answered:
- The per-leg formula that maps legs and odds to a bonus percentage. The page says no fixed tables and gives only the endpoints (0 legs gives none, 60 legs gives 1250%). Anything in between cannot be stated from published material.
- What is sent to the server when picks are added, and whether the bonus is computed in the browser or on the server. No bundle was retrieved.

**Bonus-cap conflict: resolved.**
- EV-P-003 (third-party review, July 2026) says the Ghana Win Bonus is "capped at 500%" and that other markets reach 1000–1250%.
- EV-P-004 (the operator's own page) says 1250% at 60 legs for Ghana, and states no 500% cap.
- We resolve this in favour of the operator's page, because it is the primary source. The review is third-party and does not cite its source. Our finding is that the 500% figure is not supported by BetPawa's published rules. The page is a rules summary, not the full terms and conditions, so a cap in the full T&Cs cannot be ruled out. We haven't checked those terms.

Other displayed promotions: "50% Casino Cashback" appears on the homepage (EV-P-001). We have not checked its terms.

### Phase 4: Third-party data collection. NOT ANSWERED

- Request-level data flows were not captured. No HAR was produced, so we cannot name any tracker, ad, or analytics endpoint or what it receives.
- The only domain evidence: the links and images in the retrieved text point to `betpawa.com.gh`. That says nothing about requests made by scripts.

### Phase 5: Odds movement during observation. NOT ANSWERED

- No price series was obtained, so no odds movement can be measured.

## What this evidence CANNOT show

- **Server-side odds computation is out of reach.** Even a complete browser capture only shows what the browser received. How BetPawa sets prices, and from what inputs, cannot be seen from outside.
- **No conclusion about intentional manipulation is possible** from this data. No prices were captured, so there is nothing to test for manipulation. Even complete data could not show intent.
- **No margin figures exist** in this report, because no displayed odds were captured.
- **The bonus formula between 0 and 60 legs is not established.** Only the endpoints are published, and the full T&Cs were not checked.
- **Nothing about data sharing is established**, because no request-level capture exists.
- **Domain substitution.** All page evidence is from `betpawa.com.gh`, not the requested `betpawa.gh`. The `.gh` host did not resolve from either tool.
- **The fetch tool's text is not the page.** It is converted text, so missing numbers may be a conversion artifact rather than a property of the site. That is unverified.

## Why the investigation is incomplete, and what would finish it

Automated capture was blocked by two access controls. The GitHub Actions budget on the private repo is exhausted. The sandbox token has no write access to the public `web-capture-lab` repo. These are account and permission settings, and only the account owner can change them. We did not work around either of them.

Either of these would complete Phases 1, 2, 4, and 5:
1. **Restore access:** fund or reset the Actions budget, or grant write access to `Jey-Bills/web-capture-lab`. The prepared workflow then runs one capture of `https://www.betpawa.com.gh`, with redaction and SHA-256 manifests, committed to the `captures` branch.
2. **Provide a browser export** from a machine you control: a HAR with cookies removed, plus page HTML and scripts, each with a SHA-256 hash.

## Decisions

See `reports/betpawa/decision-log.md` (D-01 to D-17).
