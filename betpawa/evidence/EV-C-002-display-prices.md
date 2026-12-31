# EV-C-002: API prices vs displayed prices; 159 s price series

## Sources (captured response bodies on `captures` branch)

- `bodies/97765ff60eceaddde321c5b6f2cf064b10a317bcf1a472194ecd4fd7f10910f9.bin` — sha256 `97765ff60eceaddde321c5b6f2cf064b10a317bcf1a472194ecd4fd7f10910f9` — GET https://www.betpawa.com.gh/api/sportsbook/v4/events/lists/by-queries?q={"queries":[{"query":{"eventType":"UPCOMING","categories":["2"]},"sort":{"popularity":"DESC"},"take":5,"view":{"marketTypes":["3743","28000810","28000850"]}},{"query":{"eventType":"LIVE","categories":["2","3","452","101"],"boosted":false},"sort":{"competitionPriority":"DESC"},"take":4},{"query":{"eventType":"UPCOMING","categories":["101"]},"take":3},{"query":{"eventType":"UPCOMING","categories":["3"]},"take":3},{"query":{"eventType":"UPCOMING","categories":["452"]},"take":3}],"keyMap":{"events.eventType-UPCOMING.categories-2.regions-.competitions-.marketTypes-.hasOdds-.startTime-.popular-.boosted-.view-.sort-popularity:DESC.take-5":"events.eventType-UPCOMING.categories-2.regions-.competitions-.marketTypes-.hasOdds-.startTime-.popular-.boosted-.view-3743,28000810,28000850.sort-popularity:DESC.take-5","events.eventType-LIVE.categories-2,3,452,101.regions-.competitions-.marketTypes-.hasOdds-.startTime-.popular-.boosted-false.view-.sort-competitionPriority:DESC.take-4":"events.eventType-LIVE.categories-2,3,452,101.regions-.competitions-.marketTypes-.hasOdds-.startTime-.popular-.boosted-false.view-.sort-competitionPriority:DESC.take-4","events.eventType-UPCOMING.categories-101.regions-.competitions-.marketTypes-.hasOdds-.startTime-.popular-.boosted-.view-.sort-.take-3":"events.eventType-UPCOMING.categories-101.regions-.competitions-.marketTypes-.hasOdds-.startTime-.popular-.boosted-.view-.sort-.take-3","events.eventType-UPCOMING.categories-3.regions-.competitions-.marketTypes-.hasOdds-.startTime-.popular-.boosted-.view-.sort-.take-3":"events.eventType-UPCOMING.categories-3.regions-.competitions-.marketTypes-.hasOdds-.startTime-.popular-.boosted-.view-.sort-.take-3","events.eventType-UPCOMING.categories-452.regions-.competitions-.marketTypes-.hasOdds-.startTime-.popular-.boosted-.view-.sort-.take-3":"events.eventType-UPCOMING.categories-452.regions-.competitions-.marketTypes-.hasOdds-.startTime-.popular-.boosted-.view-.sort-.take-3"}}
- `bodies/0acc4e11c327291d11f5382fb61b39611d643d492208e7bd2393560e0c73f68e.bin` — sha256 `0acc4e11c327291d11f5382fb61b39611d643d492208e7bd2393560e0c73f68e` — GET https://www.betpawa.com.gh/api/sportsbook/v1/combo-cards/list
- `bodies/4c944b4314fef3d56f22b4094ca40abf52370da9677ffdad6635dc950a35151b.bin` — sha256 `4c944b4314fef3d56f22b4094ca40abf52370da9677ffdad6635dc950a35151b` — GET https://www.betpawa.com.gh/api/sportsbook/v4/categories/list/2
- `snapshots/001.txt` .. `snapshots/016.txt` — `document.body.innerText` every 10 s; all 1 distinct hash(es): `00dd0ff8ae550a2243f60f0cac1065bbe9588e9c6479bb3a14d92e46b598cfea`.

## Decoded protobuf selection odds (field 4, double) and displayed values

Verbatim excerpt from `snapshots/001.txt` (Millwall FC vs Wolverhampton Wanderers, 12:30 pm Fri 01/01):

    1X2 | Full Time
    1
    3.47
    X
    3.69
    2
    2.17
    1X2 1UP | Full Time
    1
    2.01
    X
    3.75
    2
    1.57
    1X2 2UP | Full Time
    1
    3.33
    X
    3.75
    2
    2.10

These are the exact doubles in the first event of `bodies/97765ff60eceaddde321c5b6f2cf064b10a317bcf1a472194ecd4fd7f10910f9.bin` (event `40201378`, market `3743` = `1X2 | Full Time`: 3.47 / 3.69 / 2.17; market `28000810` = `1X2 1UP | Full Time`: 2.01 / 3.75 / 1.57; market `28000850` = `1X2 2UP | Full Time`: 3.33 / 3.75 / 2.10).

Verbatim excerpt from `snapshots/001.txt` (Popular Match Combos):

    8:00 pmFri 01/01
    Leeds United
    Everton FC
    England / Premier League
    1X
    Double Chance | Full Time
    Yes
    Both Teams To Score | Full Time
    Over 2.5
    Over/Under | Full Time
    3.41

The seven combo-card prices displayed (`3.41, 3.42, 3.56, 2.90, 4.59, 2.96, 2.90`) are the exact doubles in `bodies/0acc4e11c327291d11f5382fb61b39611d643d492208e7bd2393560e0c73f68e.bin` (field 2 at `.1.3` / field 1 at `.1.5.2`).

## Reconciliation

- Displayed price tokens in `snapshots/001.txt`: 78 tokens, 64 unique values in `1.00-99.99` format.
- Displayed values absent from the two protobuf responses: **0** (64/64 unique, 78/78 tokens matched exactly at two decimals).
- No browser-side odds recomputation or client rounding is needed: the server-supplied doubles are already two-decimal prices.
- The 13 protobuf floats not shown on the homepage are: five draw prices in 1UP/2UP markets (3.75, 4.28, 4.38, 4.63, 6.48), one combo leg price (1.67), and seven numeric metadata doubles (38-87) in combo cards.

## Price series over the 150 s observation

- 16 innerText snapshots taken at t = 9 s, 19 s, ..., 159 s. All 16 are byte-identical (one SHA-256).
- Exactly 1 sportsbook odds request was made (at 19:45:40.644 Z); no repeat polls, no WebSocket frames (`websocket-frames.jsonl` is empty), and no live odds update occurred during the window.
- Conclusion: **zero observed price movement on the homepage over 159 s**; this is an observation of the homepage only, not a universal claim about live or event pages.
