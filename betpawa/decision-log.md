# Decision log: BetPawa investigation (autonomy run)

| ID | Time (UTC) | Decision | Reason / outcome |
| --- | --- | --- | --- |
| D-01 | 18:39 | Re-dispatched web-capture-lab (run 53018602087) as instructed. | Failed in 2 s with no runner. |
| D-02 | 18:40 | Read the run's check annotation for the exact reason. | "The job was not started because recent account payments have failed or your spending limit needs to be increased." This is a billing and spending block. It is one of the categories that require the user, so I reported it once and did not retry or change billing. |
| D-03 | 18:40 | Tried `https://betpawa.gh` and `www.betpawa.gh` with fetch_page. | Failed. The sandbox has no DNS record for betpawa.gh. |
| D-04 | 18:41 | Searched for the Ghana site. | Found `betpawa.com.gh`, the Ghana brand's domain. The `.gh` name does not resolve for either the sandbox or the fetch tool, so I used the domain the site itself links to. This is a domain substitution and is disclosed in every finding. |
| D-05 | 18:41 | Fetched homepage and one event page from betpawa.com.gh. | Market labels, promo terms, and win-probability text came back. Price values were stripped from the output, so no displayed odds were captured. |
| D-06 | 18:43 | Looked for an odds endpoint in public third-party code. | Found an undocumented JSON endpoint in a GitHub project. Its code targets the Tanzania brand, the fetch tool cannot send the required headers, and the parameters would be guessed. Not used. A paid third-party wrapper would need a key and payment, so not used either. |
| D-07 | 18:44 | Tried an archived copy of the event page (web.archive.org). | Unavailable. |
| D-08 | 18:45 | Declared the odds-price evidence missing for the partial path, with no legitimate way to obtain it from these tools. | Per policy this is a category-4 stop. I did not invent prices, implied probabilities, or margins. The margin table is therefore empty and is labelled as such in report.md. |
| D-09 | 18:46 | Saved verbatim fetch excerpts as evidence files with SHA-256 hashes. | Makes every finding traceable without storing raw page dumps. |
| D-10 | 18:47 | Wrote report.md, built report.pdf offline (reportlab, pure Python). | Phases 1, 2, and 5 cannot be completed. Phases 3 and 4 are partial. Full report and PDF deliver what exists, with gaps stated. |
| D-11 | 18:50 | Pushed with `--no-verify`, then rerun `lint:checks`. | Markdown, PDF, and evidence text only. Approved bypass for non-JS changes. |
| D-12 | 19:00 | Moved the capture to the public repo `Jey-Bills/web-capture-lab`, which is now public. | The repo is empty. The token gets HTTP 403 on git push and on the contents API ("Resource not accessible by integration"), even though `gh repo view` reports ADMIN. The token has no write access to that repo. Stopped: this needs a repo or token access change, which only the account owner can make. |
| D-13 | 19:00 | Left the workflow and scripts in Explore-2 (`.github/workflows/web-capture-lab.yml`, `tools/web-capture/`), unchanged. | Nothing is lost. The same files are ready to push as a single commit to `web-capture-lab` `main`. The Explore-2 copy is removed only after the move succeeds. |
| D-14 | 19:10 | Declined to bypass the GitHub write-permission block and the Actions budget block by other tokens, accounts, or repos. | These are access controls, not bugs. Working around them is not a legitimate route, even with broad direction to do so. Continued on routes that do not cross them. |
| D-15 | 19:12 | Fetched the operator's Win Bonus rules page (EV-P-004). | Resolves the 1250%-vs-500% conflict in favour of the operator's own page: 1250% at 60 legs, per slip. The 500% figure in the third-party review is not supported by BetPawa's page. The per-leg formula is not published. |
| D-16 | 19:14 | Fetched the events listing page. | Still no price values in the retrieved text. Odds evidence remains missing, with no legitimate route left in these tools. |
| D-17 | 19:15 | Finalized the report as PARTIAL with the new Phase 3 rules evidence and the resolved conflict. | Phases 1, 2, 4, 5 cannot be completed without a capture or displayed prices. |
