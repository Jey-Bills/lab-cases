# EV-C-001: successful browser capture (GitHub Actions, lab-cases)

- Workflow: `web-capture-lab`, run `53027671809`, attempt 1, job `capture` (all steps success).
- Run URL: https://github.com/Jey-Bills/lab-cases/actions/runs/53027671809
- Branch: `captures`, run directory `runs/53027671809-1`, commit `0a5762b928c7e9bf63654cc3654872032a2408ba`.
- Clone verified: `sha256sum -c SHA256SUMS` -> 156/156 files OK, 0 FAILED.
- Target: https://www.betpawa.com.gh (final URL https://www.betpawa.com.gh/), HTTP 200, `blocked`: False, `error`: None.
- Window: 2026-12-31T19:45:39.048+00:00 to 2026-12-31T19:48:18.517+00:00 (150 s), Chromium 161.0.8219.4, Playwright 1.66.1, Africa/Accra, en-GB, 1366x900, no login, no clicks on bet controls, no bets.
- Artifacts: 259 HAR entries, 8 distinct hosts, 132 response body files, 0 WebSocket frames, 16 innerText snapshots (every 10 s).
- Redaction: {
 "headers": "cookie, set-cookie, authorization, token, session, secret, api-key, csrf, xsrf, auth",
 "query_params": "token, session, secret, key, auth, sid, password, msisdn, phone, email, user, customer, account",
 "json_keys": "token, session, secret, password, msisdn, phone, email, mobile, customer, userid, account id, bvn, dob, birth, address, ip",
 "scope": "HAR headers/cookies/query, JSON response and request bodies, websocket JSON. JavaScript bundles and HTML are stored unmodified."
}
