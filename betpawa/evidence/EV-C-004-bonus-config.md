# EV-C-004: Win Bonus client configuration and payout algorithm

- Config source: `bodies/379729467dfaca6216cd989958bde025425b02fe809aaccc86481c7a838760ba.json` — sha256 `379729467dfaca6216cd989958bde025425b02fe809aaccc86481c7a838760ba` — GET https://www.betpawa.com.gh/api/preference/v1/brand-component-data?language=en
- Calculator source: `bodies/7c073f558f21bb682ec123a801b98e8d6b31fce5b15918950fe2787ae9723859.js` — sha256 `7c073f558f21bb682ec123a801b98e8d6b31fce5b15918950fe2787ae9723859` — GET https://www.betpawa.com.gh/_next/static/chunks/calculator-bundle-8b76a65fdc41eff2.js

## `bonusConfigurations` (verbatim values)

- `bonusSchemeId`: `6afd963cf6bb0b5af0a36523`
- `houseEVToGiveBackToPunter`: 0.8
- `itemMarginReductionFactor`: 2
- `maxItemMargin`: 1.2; `minItemMargin`: 1; `minEligibleItemPrice`: 1.2
- `minimumHouseEV`: 0; `proportionForCutPlus`: 0; `legBonus`: None
- `minMaxMultipliers`: all rows have `minMultiplier = 1`; `legs:maxMultiplier` pairs:

    1:1, 2:1.02, 3:1.05, 4:1.08, 5:1.12, 6:1.16, 7:1.2, 8:1.25, 9:1.3, 10:1.35, 11:1.4, 12:1.45, 13:1.5, 14:1.55, 15:1.6, 16:1.7, 17:1.8, 18:1.9, 19:2, 20:2.1, 21:2.25, 22:2.35, 23:2.5, 24:2.7, 25:2.8, 26:3, 27:3.1, 28:3.25, 29:3.5, 30:4.5, 31:4.55, 32:4.6, 33:4.65, 34:4.75, 35:4.85, 36:4.95, 37:5, 38:5.25, 39:5.5, 40:6, 41:6.1, 42:6.2, 43:6.3, 44:6.4, 45:6.5, 46:6.75, 47:7, 48:7.25, 49:7.5, 50:7.95, 51:8.41, 52:8.86, 53:9.32, 54:9.77, 55:10.23, 56:10.68, 57:11.14, 58:11.59, 59:12.05, 60:13.5

- At 60 legs `maxMultiplier = 13.5`, i.e. a maximum bonus of 12.5 = **1250%**, matching EV-P-001 and EV-P-004. There is no 500% cap in the configuration.

## Client-side algorithm (`com.betpawa.bonus.dynamic.v6.DynamicBonusCalculator`, module 74510)

Verbatim core function `B(t,n,i,e,r)` (odds-derived bonus multiplier):

    for(var s=1,o=n.items,...){s*=h.price}                 // m = product of eligible leg prices
    for(...){p*=u.getWinProbabilityAdjustedForVoid(g)}      // p = product of void-adjusted win probabilities
    var d,b=e/p,_=m+b,x=l.g7(_/m),y=Math.max(1,x);          // e = EV giveback P; y = 1 + P/m
    ... lookup r.minMaxMultipliers by legs ...
    var $=B.maxMultiplier,M=Math.min(y,$),E=B.minMultiplier,S=Math.max(M,E);
    V=m*S, I=l.g7(V), A=l.g7(n.stake*V), q=l.g7(n.stake*m), W=A-q, D=W/(q-n.stake);
    return new R(l.g7(m),S,b,W,I,A,D)

Preceding `calculate` computes P (bonus EV available) from the eligible legs (`price >= 1.20`):

    getWinProbabilityAdjustedForVoid(t) = t.winProbability + t.voidProbability/t.price  (or 1/t.price if absent)
    L = product over eligible legs of 1/(winProbabilityAdjustedForVoid * price)
    b = 1 - 1/L
    _ = product over eligible legs of getReducedItemMargin(...)   [itemMarginReductionFactor=2, clamped 1..1.2]
    w = (1 - 1/_) * houseEVToGiveBackToPunter (0.8)
    P = max(0, b - w < minimumHouseEV ? -minimumHouseEV : w)

Thus the browser computes `winBonusMultiplier = clamp(1 + P/m, minMultiplier, maxMultiplier[legs])` and `netWinBonusPercentage = winBonusAmount / (round(stake*m) - stake)`. The bonus is not a fixed percentage per leg: it depends on the selected prices and server-supplied probabilities, bounded by the per-leg cap table. This reconciles the operator page's "calculated per bet with no fixed tables" wording with the existence of a per-leg cap table. Whether the server recomputes the bonus at bet placement cannot be established without placing a bet (out of scope).
