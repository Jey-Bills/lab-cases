# web-capture-lab

Manual GitHub Actions workflow that captures a public web page from a GitHub
runner, because the sandbox cannot reach the target host directly.

Run it: `gh workflow run web-capture-lab.yml -f target_url=https://www.betpawa.gh -f capture_seconds=150`

What a run does:

1. `capture.py`: headless Chromium (Playwright 1.66.1, Africa/Accra, en-GB). Loads the page once, takes no clicks, scrolls, and watches for 150 s. It records a HAR with response bodies, websocket frames, and innerText snapshots every 10 s.
2. If the browser capture fails or is blocked, `curl_scrape.py` saves the page HTML and every script it references (no JavaScript runs).
3. Every file gets a SHA256SUMS line. The output is committed to the orphan `captures` branch under `runs/<run_id>-<attempt>/`.

Redaction runs before anything is written. Raw HAR never leaves the runner.

- Headers: cookie, set-cookie, authorization, and token-, session-, secret-, api-key-, csrf-, xsrf-, auth-named headers are replaced with `[REDACTED]`.
- Query parameters and JSON keys: token, session, secret, password, msisdn, phone, email, mobile, customer, userid, account id, bvn, dob, birth, address, and ip fields are replaced.
- JavaScript bundles and HTML are stored unmodified (they are public code, not session data). The curl fallback applies a token/session value scrub to HTML only.

Nothing here logs in, places a bet, or submits a form.
