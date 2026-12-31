# EV-C-003: implied probabilities and house margins (from captured protobuf)

Source: `bodies/97765ff60eceaddde321c5b6f2cf064b10a317bcf1a472194ecd4fd7f10910f9.bin` (sha256 `97765ff60eceaddde321c5b6f2cf064b10a317bcf1a472194ecd4fd7f10910f9`), decoded selection odds (field 4 double) and server `winProbability` / `voidProbability` (field 10).
Formula: implied probability of a selection = 1/odds; market overround (margin) = sum(1/odds) - 1 across all selections of one market.
Server probabilities are the separate `winProbability` / `voidProbability` fields supplied on 71 selections (the five Championship events and the live/eFootball events); `sum(prob)` is shown where present. 26 priced markets across 18 events are listed below; two suspended markets with `odds = 0.0` are excluded.

| Event ID | Event | Market | Selections (label:odds) | Sum 1/odds | Margin % | Sum server prob |
| --- | --- | --- | --- | ---: | ---: | ---: |
| 40201378 | Millwall FC - Wolverhampton Wanderers | 1X2 / Full Time | 1:3.47, X:3.69, 2:2.17 | 1.020017 | 2.002 | 0.999995 |
| 40201378 | Millwall FC - Wolverhampton Wanderers | 1X2 1UP / Full Time | 1:2.01, X:3.75, 2:1.57 | 1.401122 | 40.112 | 1.341800 |
| 40201378 | Millwall FC - Wolverhampton Wanderers | 1X2 2UP / Full Time | 1:3.33, X:3.75, 2:2.10 | 1.043157 | 4.316 | 1.025511 |
| 40201373 | Middlesbrough FC - Preston North End | 1X2 / Full Time | 1:1.32, X:6.40, 2:9.57 | 1.018319 | 1.832 | 0.999991 |
| 40201373 | Middlesbrough FC - Preston North End | 1X2 1UP / Full Time | 1:1.20, X:6.48, 2:3.27 | 1.293465 | 29.346 | 1.246728 |
| 40201373 | Middlesbrough FC - Preston North End | 1X2 2UP / Full Time | 1:1.29, X:6.48, 2:9.04 | 1.040134 | 4.013 | 1.018542 |
| 40201365 | Bristol City - West Ham United | 1X2 / Full Time | 1:5.24, X:4.21, 2:1.69 | 1.020085 | 2.009 | 0.999996 |
| 40201365 | Bristol City - West Ham United | 1X2 1UP / Full Time | 1:2.49, X:4.28, 2:1.38 | 1.359889 | 35.989 | 1.302850 |
| 40201365 | Bristol City - West Ham United | 1X2 2UP / Full Time | 1:5.03, X:4.28, 2:1.65 | 1.038513 | 3.851 | 1.021428 |
| 40201406 | Norwich City - Lincoln City | 1X2 / Full Time | 1:1.68, X:4.31, 2:5.19 | 1.019935 | 1.993 | 1.000002 |
| 40201406 | Norwich City - Lincoln City | 1X2 1UP / Full Time | 1:1.37, X:4.38, 2:2.46 | 1.364742 | 36.474 | 1.308172 |
| 40201406 | Norwich City - Lincoln City | 1X2 2UP / Full Time | 1:1.64, X:4.38, 2:4.97 | 1.039274 | 3.927 | 1.022806 |
| 40201353 | Swansea City - Charlton Athletic | 1X2 / Full Time | 1:1.59, X:4.56, 2:5.78 | 1.021239 | 2.124 | 1.000001 |
| 40201353 | Swansea City - Charlton Athletic | 1X2 1UP / Full Time | 1:1.33, X:4.63, 2:2.56 | 1.358487 | 35.849 | 1.306353 |
| 40201353 | Swansea City - Charlton Athletic | 1X2 2UP / Full Time | 1:1.56, X:4.63, 2:5.49 | 1.039158 | 3.916 | 1.023322 |
| 39542159 | Charlotte Hornets - San Antonio Spurs | Moneyline / Full Time (incl. OT) | 1:2.80, 2:1.34 | 1.103412 | 10.341 | 1.000000 |
| 40416361 | AZ Alkmaar (Carlos) - RSC Anderlecht (Kratos) | 1X2 / Full Time | 1:2.00, X:3.35, 2:2.80 | 1.155650 | 15.565 | 1.000000 |
| 40404732 | Argentina (Mateo) - Italy (Luigi) | 1X2 / Full Time | 1:2.15, X:4.60, 2:2.14 | 1.149797 | 14.980 | 1.000007 |
| 40404734 | Switzerland (Alexander) - Germany (Conde) | 1X2 / Full Time | 1:1.99, X:4.90, 2:2.25 | 1.151039 | 15.104 | 1.000001 |
| 40435818 | Dinamo Zagreb (Thunder) - Stade Rennais (Penn) | 1X2 / Full Time | 1:2.60, X:2.65, 2:2.60 | 1.146589 | 14.659 | 1.000002 |
| 40201329 | Ferris State Bulldogs - Michigan Tech Huskies | Moneyline / Full Time (incl. OT) | 1:1.61, 2:2.07 | 1.104210 | 10.421 | 1.000000 |
| 39569999 | Atlanta Hawks - Milwaukee Bucks | Moneyline / Full Time (incl. OT) | 1:1.20, 2:4.80 | 1.041667 | 4.167 | 1.000007 |
| 40129695 | UT Arlington Mavericks - Jacksonville Dolphins | Moneyline / Full Time (incl. OT) | 1:1.51, 2:2.30 | 1.097034 | 9.703 | 1.000000 |
| 40433394 | Cabrera, Lizette - Liutova, Kristina | Match Winner | 1:9.75, 2:1.03 | 1.073438 | 7.344 | 0.999999 |
| 40433392 | Burrage, Jodie - Day, Kayla | Match Winner | 1:2.55, 2:1.48 | 1.067833 | 6.783 | 0.999994 |
| 40454049 | Zakharova, Anastasia - Begu, Irina-Camelia | Match Winner | 1:1.31, 2:3.25 | 1.071051 | 7.105 | 1.000006 |

Notes:
- For all five Championship `1X2 | Full Time` markets, `sum(1/odds)` is 1.018319-1.021239 (1.832%-2.124% margin) and the server `winProbability` values sum to 1.000000 (fair probabilities). The displayed `Win Probability` percentages on the event page (28% / 26% / 46% for Millwall / Draw / Wolves, EV-P-002) are the rounded server probabilities 0.280845 / 0.263772 / 0.455378.
- `1X2 1UP | Full Time` (early payout if a team goes one goal ahead) carries 29.346%-40.112% margin; `1X2 2UP | Full Time` 3.851%-4.316%.
- eFootball 1X2 markets: 14.659%-15.104%; basketball moneyline: 4.167%-10.421%; tennis match winner: 6.783%-7.344%.
- Two live eFootball events had `odds = 0.0` on all three selections (market suspended / no price) and are excluded from the table.
