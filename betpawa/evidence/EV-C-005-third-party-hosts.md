# EV-C-005: third-party request inventory

Source: `capture.har` and `hosts.json` from run `53027671809-1`. All cookie/authorization/token headers were `[REDACTED]` before commit. Pseudonymous GA/Ads client and session IDs are omitted below (parameter names only).

| Host | Requests | Bytes | Role |
| --- | ---: | ---: | --- |
| www.google.com | 4 | 42 | Google Ads remarketing / CCM / 1p-user-list |
| o318738.ingest.us.sentry.io | 2 | 4 | Sentry JS SDK 10.76.2 session envelopes (project 4509988594384896) |
| analytics.google.com | 2 | 0 | GA4 measurement (G-81NDDTKQDC) |
| www.googletagmanager.com | 1 | 723096 | Google Tag Manager container GTM-TWK49GS |
| googleads.g.doubleclick.net | 1 | 6575 | Google Ads conversion (ID 342114372) |
| stats.g.doubleclick.net | 1 | 0 | GA4/DoubleClick collect |
| ad.doubleclick.net | 1 | 0 | DoubleClick CCM |

First-party host `www.betpawa.com.gh`: 247 requests, 7,829,726 bytes. Total 259 requests across 8 hosts.

## Per-request detail (12 third-party requests)

| Time (UTC) | Method | Endpoint | Query parameter names |
| --- | --- | --- | --- |
| 2026-12-31T19:45:40.009Z | POST | o318738.ingest.us.sentry.io/api/4509988594384896/envelope/ | sentry_version, sentry_key, sentry_client |
| 2026-12-31T19:45:40.010Z | POST | o318738.ingest.us.sentry.io/api/4509988594384896/envelope/ | sentry_version, sentry_key, sentry_client |
| 2026-12-31T19:45:40.064Z | GET | www.googletagmanager.com/gtm.js | id |
| 2026-12-31T19:45:40.229Z | GET | googleads.g.doubleclick.net/pagead/viewthroughconversion/342114372/ | random, cv, fst, fmt, bg, guid, async, en, gtm, gcd, dma, tag_exp, u_w, u_h, url, rcb, frm, tiba, hn, npa, pscdl, auid, uaa, uab, uafvl, uamb, uam, uap, uapv, uaw, data, ept |
| 2026-12-31T19:45:40.230Z | POST | www.google.com/rmkt/collect/342114372/ | random, cv, fst, fmt, bg, guid, async, en, gtm, gcd, dma, tag_exp, u_w, u_h, url, rcb, frm, tiba, hn, npa, pscdl, auid, uaa, uab, uafvl, uamb, uam, uap, uapv, uaw, data, ept, gcp |
| 2026-12-31T19:45:40.242Z | POST | analytics.google.com/g/collect | v, tid, gtm, _p, _gaz, gcd, npa, dma, _eu, cid, frm, ir, pscdl, rcb, sr, uaa, uab, uafvl, uam, uamb, uap, uapv, uaw, ul, gaf, _s, tag_exp, dl, dt, sid, sct, seg, en, _fv, _nsi, _ss, epn.event_timestamp, ep.container_version, ep.bp_country, up.screen_resolution, tfd |
| 2026-12-31T19:45:40.242Z | POST | stats.g.doubleclick.net/g/collect | v, tid, cid, gtm, rcb, aip, dma, gcd, npa, frm, tag_exp |
| 2026-12-31T19:45:40.245Z | POST | www.google.com/ccm/collect | rcb, frm, apvc, ae, auid, dt, en, dl, scrsrc, rnd, navt, npa, ep.ads_data_redaction, gtm, gcd, dma, tag_exp, tft, tfd, fmt |
| 2026-12-31T19:45:40.245Z | POST | ad.doubleclick.net/ccm/s/collect | auid, gtm, fmt |
| 2026-12-31T19:45:40.246Z | POST | www.google.com/ccm/collect | rcb, frm, apvc, auid, dt, tid, en, dl, scrsrc, rnd, navt, npa, gtm, gcd, dma, tag_exp, tft, tfd, tids, fmt |
| 2026-12-31T19:45:40.289Z | GET | www.google.com/pagead/1p-user-list/342114372/ | random, cv, fst, fmt, bg, guid, async, en, gtm, gcd, dma, tag_exp, u_w, u_h, url, rcb, frm, tiba, hn, npa, pscdl, auid, uaa, uab, uafvl, uamb, uam, uap, uapv, uaw, data, ept, is_vtc, cid, random, rmt_tld, ipr |
| 2026-12-31T19:45:45.707Z | POST | analytics.google.com/g/collect | v, tid, gtm, _p, gcd, npa, dma, _eu, cid, frm, ir, pscdl, rcb, sr, uaa, uab, uafvl, uam, uamb, uap, uapv, uaw, ul, gaf, _s, tag_exp, sid, sct, seg, dl, dt, en, epn.event_timestamp, ep.container_version, ep.bp_country, ep.site_release, ep.site_theme, ep.site_language, ep.bp_projects, ep.state, ep.hidden, _et, tfd |

## What is transmitted

- GA4 `page_view` and `usp_view` events include `tid` (G-81NDDTKQDC), `cid`/`sid` pseudonymous IDs, `dl` (page URL), `dt` (page title), `sr` (1366x900), `ul` (en-gb), `uafvl`/`uaa`/`uap` (browser/OS fingerprint fields), `ep.container_version` (303), `ep.bp_country` (US — runner IP geolocation, not the user's country), `ep.site_release` (3.13.22), `ep.site_theme` (light), `ep.site_language` (en), `ep.bp_projects` (`accountHelpSplit|passkeys|selfExclusionRedesign|statementsV2`), `ep.state` (`not-logged-in`), `ep.hidden` (false).
- Google Ads / DoubleClick requests carry conversion ID 342114372, GTM ID, `auid`/`cid`, page URL/title, viewport, and user-agent fields.
- Sentry receives two session envelopes with `sentry.javascript.nextjs/10.76.2` and a release/session ID; the SDK DSN and public Firebase/Turnstile client keys appear in `env.js` (public client config; no session tokens or personal identifiers were captured).
- No login occurred, so no account identifiers, phone numbers, or payment data were sent. No cookies were included in the stored HAR (redacted).
