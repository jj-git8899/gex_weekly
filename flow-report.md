# Options Flow Report (v1.3) — 2026-12-31

**Run stats:** 56/56 tickers fetched · 0 failed · 43,684 contracts

## Market Regime

**neutral risk · contango (VIX/VIX3M=0.89, DoD +0.01) · negative gamma (moves amplified) · elevated vol · choppy/rangebound — momentum tilted**

`Vol: ELEVATED · Trend: CHOP · Risk: NEUTRAL · Gamma: NEGATIVE · SPY GEX: $-4,446M`

_Risk inputs (ratio vs its 20-day average): XLY/XLP above, HYG/LQD above, SMH/SPY below, IWM/SPY below, SPY/TLT above (3 of 5 above; 4+ = risk-on, 1 or fewer = risk-off; the headline label changes after 2 nights in a row)._

_1-day moves: SPY -0.8% · QQQ -1.1%._

_Pipeline knobs: mom×0.85 · conviction≥0.80_

_Expected range next session: SPY ±0.7% · QQQ ±1.0% (0.8 × ATM IV × √(1/252); size, not direction)._

_Expected-range check (12-23 to 12-30, 5 sessions): actual next-session moves averaged SPY 0.9×, QQQ 0.6× of the expected range (about 1.0× when the options price moves fairly)._

## Strength rank (all tickers by composite)

_Describes current trend and flow. It has not predicted returns so far._

_ΔRank vs 2026-12-30 (last clean session; bad or degraded nights are never a baseline)._

| Rank (of 50)   | Ticker   | Composite   | Trend%   | Mom%   | Flow%   | Rot%   | Conviction   | ΔRank   | Exp. 5d move   |
|:---------------|:---------|:------------|:---------|:-------|:--------|:-------|:-------------|:--------|:---------------|
| 1              | CRWD     | 85.6        | 98       | 85     | 75      | 92     | NEUTRAL      | 0       | ±6%            |
| 2              | RIOT     | 84.3        | 75       | 63     | 92      | 74     | NEUTRAL      | 0       | —              |
| 3              | TSLA     | 71.8        | 73       | 57     | 70      | 80     | NEUTRAL      | +9      | ±6%            |
| 4              | SMCI     | 68.5        | 47       | 51     | 87      | 40     | NEUTRAL      | +29     | ±8%            |
| 5              | GOOGL    | 65.1        | 42       | 39     | 85      | 47     | NEUTRAL      | +2      | ±4%            |
| 6              | AAPL     | 63.9        | 89       | 79     | 43      | 89     | NEUTRAL      | 0       | ±3%            |
| 7              | HIVE     | 63.4        | 20       | 23     | 100     | 20     | CONFLICT     | +2      | —              |
| 8              | SNDK     | 62.4        | 48       | 59     | 74      | 44     | NEUTRAL      | +7      | ±10%           |
| 9              | NET      | 62.3        | 100      | 100    | 30      | 99     | CONFLICT     | -5      | ±7%            |
| 10             | AI       | 60.9        | 17       | 24     | 98      | 14     | CONFLICT     | +4      | —              |
| 11             | SPCX     | 58.2        | 72       | 69     | 47      | N/A    | NEUTRAL      | -3      | ±5%            |
| 12             | AMZN     | 57.5        | 91       | 73     | 29      | 96     | CONFLICT     | -9      | ±4%            |
| 13             | AVGO     | 57.3        | 94       | 79     | 26      | 94     | CONFLICT     | -2      | ±5%            |
| 14             | WULF     | 57.0        | 38       | 50     | 74      | 31     | CONFLICT     | +28     | —              |
| 15             | QCOM     | 56.5        | 56       | 53     | 57      | 55     | NEUTRAL      | +29     | —              |
| 16             | NVDA     | 56.3        | 31       | 45     | 78      | 30     | CONFLICT     | +3      | ±6%            |
| 17             | MARA     | 54.4        | 16       | 20     | 87      | 12     | CONFLICT     | +9      | —              |
| 18             | MRVL     | 54.0        | 62       | 61     | 47      | 56     | NEUTRAL      | +16     | ±7%            |
| 19             | SMR      | 52.7        | 2        | 3      | 96      | 1      | CONFLICT     | -2      | —              |
| 20             | GLD      | 50.9        | 45       | 46     | 56      | 44     | NEUTRAL      | +11     | ±3%            |
| 21             | SPY      | 50.4        | 78       | 72     | 27      | 73     | CONFLICT     | +1      | ±2%            |
| 22             | XLF      | 49.2        | 80       | 65     | 23      | 82     | CONFLICT     | +16     | —              |
| 23             | IONQ     | 49.0        | 36       | 41     | 60      | 40     | NEUTRAL      | -13     | —              |
| 24             | SLV      | 48.5        | 23       | 21     | 70      | 29     | CONFLICT     | +6      | ±5%            |
| 25             | QQQ      | 48.3        | 69       | 64     | 31      | 61     | NEUTRAL      | -7      | ±2%            |
| 26             | TSM      | 48.0        | 59       | 64     | 38      | 48     | NEUTRAL      | +10     | ±5%            |
| 27             | IBIT     | 47.6        | 30       | 42     | 63      | 27     | NEUTRAL      | +23     | ±6%            |
| 28             | GOOG     | 47.0        | 39       | 36     | 54      | 46     | NEUTRAL      | +18     | ±4%            |
| 29             | ETHA     | 45.8        | 33       | 46     | 57      | 32     | NEUTRAL      | +11     | ±7%            |
| 30             | INTC     | 44.7        | 44       | 54     | 45      | 33     | NEUTRAL      | -17     | ±9%            |
| 31             | HIMS     | 44.5        | 5        | 9      | 78      | 12     | CONFLICT     | +18     | —              |
| 32             | CIFR     | 43.3        | 12       | 18     | 70      | 8      | CONFLICT     | -3      | —              |
| 33             | OKLO     | 42.8        | 8        | 8      | 73      | 13     | CONFLICT     | +10     | —              |
| 34             | COIN     | 42.7        | 19       | 22     | 63      | 19     | NEUTRAL      | +3      | ±8%            |
| 35             | UNH      | 42.4        | 70       | 59     | 19      | 76     | CONFLICT     | -30     | ±5%            |
| 36             | XLU      | 38.5        | 77       | 63     | 6       | 79     | CONFLICT     | -4      | —              |
| 37             | MSTR     | 37.6        | 22       | 32     | 51      | 15     | NEUTRAL      | -14     | ±10%           |
| 38             | TLT      | 36.9        | 52       | 44     | 24      | 60     | NEUTRAL      | -22     | ±1%            |
| 39             | BABA     | 36.9        | 41       | 46     | 34      | 38     | NEUTRAL      | +6      | ±5%            |
| 40             | SMH      | 36.8        | 55       | 60     | 22      | 48     | NEUTRAL      | -1      | ±5%            |
| 41             | EOSE     | 36.1        | 9        | 15     | 59      | 10     | NEUTRAL      | -17     | —              |
| 42             | RGTI     | 35.9        | 25       | 27     | 45      | 26     | NEUTRAL      | -21     | —              |
| 43             | CLSK     | 34.7        | 11       | 16     | 55      | 8      | NEUTRAL      | -18     | —              |
| 44             | OPEN     | 30.1        | 3        | 4      | 53      | 6      | NEUTRAL      | -17     | —              |
| 45             | NFLX     | 27.0        | 34       | 36     | 21      | 43     | NEUTRAL      | -17     | ±6%            |
| 46             | ARM      | 26.9        | 50       | 60     | 7       | 43     | NEUTRAL      | -11     | ±9%            |
| 47             | CRWV     | 25.7        | 28       | 43     | 24      | 25     | NEUTRAL      | +1      | ±10%           |
| 48             | RKLB     | 24.6        | 27       | 28     | 23      | 36     | NEUTRAL      | -1      | ±8%            |
| 49             | IREN     | 24.2        | 6        | 18     | 39      | 3      | NEUTRAL      | -8      | ±12%           |
| 50             | QBTS     | 19.2        | 14       | 11     | 24      | 18     | NEUTRAL      | -30     | —              |
| —              | XLE      | 71.5†       | 97       | 88     | N/A     | 87     | NEUTRAL      | ·       | —              |
| —              | XLP      | 70.8†       | 95       | 83     | N/A     | 91     | NEUTRAL      | ·       | —              |
| —              | XLV      | 69.4†       | 92       | 82     | N/A     | 91     | NEUTRAL      | ·       | —              |
| —              | XLRE     | 67.2†       | 88       | 69     | N/A     | 88     | NEUTRAL      | ·       | —              |
| —              | BIL      | 66.5†       | 86       | 79     | N/A     | 76     | NEUTRAL      | ·       | —              |
| —              | XLY      | 65.8†       | 84       | 68     | N/A     | 86     | NEUTRAL      | ·       | —              |
| —              | XLB      | 65.1†       | 83       | 79     | N/A     | 74     | NEUTRAL      | ·       | —              |
| —              | XLC      | 64.4†       | 81       | 69     | N/A     | 80     | NEUTRAL      | ·       | —              |
| —              | XLI      | 57.9†       | 67       | 58     | N/A     | 66     | NEUTRAL      | ·       | —              |
| —              | XLK      | 57.2†       | 66       | 65     | N/A     | 57     | NEUTRAL      | ·       | —              |
| —              | CPER     | 56.5†       | 64       | 63     | N/A     | 55     | NEUTRAL      | ·       | —              |
| —              | HYG      | 55.0†       | 61       | 47     | N/A     | 68     | NEUTRAL      | ·       | —              |
| —              | IWM      | 53.6†       | 58       | 53     | N/A     | 58     | NEUTRAL      | ·       | —              |
| —              | LQD      | 51.4†       | 53       | 40     | N/A     | 65     | NEUTRAL      | ·       | —              |
| —              | AAPX     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ANT      | N/A         | N/A      | N/A    | 30      | N/A    | INSUFFICIENT | ·       | ±8%            |
| —              | NVDU     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | NVDX     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | TSLL     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | ±11%           |
| —              | ^GSPC    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^SKEW    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^VIX     | N/A         | N/A      | N/A    | 14      | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^VIX3M   | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^VVIX    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |

_† no flow reading; flow counted as neutral in the composite, so the name is not ranked (—) and never a rank mover._

_Exp. 5d move: the typical size of a 5-session move priced by the options (0.8 × ATM IV × √(5/252)); size, not direction._

_Expected-move check (2026-12-24): actual 5-session moves averaged 0.87 of the one-sd implied move over the last 60 resolved sessions (fair 0.80; warn outside 0.65–0.95)._

## Sector Rotation / Relative Strength (top 15)

| Ticker   |   RS Rating |   Rel Str 63d | RS New-High   | Dual-Mom   |
|:---------|------------:|--------------:|:--------------|:-----------|
| CRWD     |          99 |           6.3 | No            | above cash |
| NET      |          97 |          21.9 | No            | above cash |
| AMZN     |          96 |          13.8 | No            | above cash |
| XLE      |          94 |           5.7 | No            | above cash |
| AAPL     |          93 |           7.2 | No            | above cash |
| AVGO     |          91 |          17.8 | No            | above cash |
| XLV      |          90 |          13.5 | No            | above cash |
| XLP      |          88 |          15.5 | No            | above cash |
| XLRE     |          86 |          13.5 | No            | above cash |
| XLY      |          85 |          12.6 | No            | below cash |
| RIOT     |          83 |          -8.3 | No            | above cash |
| XLF      |          82 |           8.1 | No            | below cash |
| UNH      |          80 |           1.5 | No            | above cash |
| XLC      |          78 |           9   | No            | below cash |
| BIL      |          77 |           6   | No            | below cash |

## Option Skew — Extremes (top/bottom 8)

_Board-wide: protection demand in its usual range across the board (typical name z -0.3 vs its own norm; of the 30 names with a fit tonight and 10+ prior sessions; 2 fitted with shorter history left out: 2 at z +1 or more, 4 at −1 or less). Hedging arrows are measured net of this move._

| Ticker   | Group    | Tilt        | Skew25 (vol pts)   | 90-110   | ATM IV %   | Skew/IV   | 1d Skew25   | 1d Skew/IV   | Hedging                       | z    | Flow        | Positioning   |
|:---------|:---------|:------------|:-------------------|:---------|:-----------|:----------|:------------|:-------------|:------------------------------|:-----|:------------|:--------------|
| SPY      | top 8    | put-skewed  | 5.2                | 11.6     | 14.5       | 0.36      | +0.3        | -0.01        | steady → ~ (vol-level effect) | +0.7 | Neutral +19 |               |
| QQQ      | top 8    | put-skewed  | 6.4                | 13.2     | 20.7       | 0.31      | +0.4        | +0.01        | hedging building ↑            | +1.6 | Neutral +17 |               |
| AAPL     | top 8    | put-skewed  | 4.9                | 8.0      | 25.6       | 0.19      | +0.4        | 0.00         | steady →                      | +0.3 | Neutral -11 |               |
| IBIT     | top 8    | put-skewed  | 8.2                | 8.3      | 55.8       | 0.15      | +0.7        | +0.01        | steady →                      | -0.3 | Neutral -16 |               |
| SMH      | top 8    | put-skewed  | 6.4                | 8.4      | 44.1       | 0.14      | -0.6        | -0.02        | steady → ~ (vol-level effect) | 0.0  | Neutral -12 |               |
| AMZN     | top 8    | put-skewed  | 4.6                | 7.4      | 31.9       | 0.14      | +0.8        | +0.02        | steady →                      | +1.0 | Neutral -1  |               |
| SPCX     | top 8    | put-skewed  | 5.8                | 6.5      | 47.2       | 0.12      | +2.0        | +0.04        | n/a (short history)           |      | Neutral +2  |               |
| AVGO     | top 8    | put-skewed  | 5.1                | 6.0      | 42.6       | 0.12      | +1.2        | +0.03        | steady →                      | +0.9 | Neutral -8  |               |
| SLV      | bottom 8 | call-skewed | -1.0               | 0.0      | 47.6       | -0.02     | -1.6        | -0.04        | hedging easing ↓              | -1.2 | Neutral +5  |               |
| IREN     | bottom 8 | put-skewed  | 2.5                | 2.1      | 109.4      | 0.02      | -4.6        | -0.04        | steady →                      | -0.5 | Neutral +13 |               |
| GLD      | bottom 8 | put-skewed  | 0.7                | 2.0      | 26.2       | 0.02      | -0.5        | -0.02        | steady →                      | -0.9 | Neutral +3  |               |
| CRWD     | bottom 8 | put-skewed  | 2.0                | 2.8      | 57.2       | 0.03      | -1.0        | -0.02        | steady →                      | -0.4 | Neutral +6  |               |
| COIN     | bottom 8 | put-skewed  | 2.6                | 2.9      | 71.4       | 0.04      | -0.3        | -0.01        | steady →                      | -0.5 | Neutral +2  |               |
| INTC     | bottom 8 | put-skewed  | 3.0                | 1.5      | 80.5       | 0.04      | +0.5        | +0.01        | steady →                      | -0.2 | Neutral -6  |               |
| RKLB     | bottom 8 | put-skewed  | 2.7                | 2.1      | 70.8       | 0.04      | +2.2        | +0.03        | steady →                      | -0.1 | Neutral +1  |               |
| SNDK     | bottom 8 | put-skewed  | 3.9                | 2.5      | 91.8       | 0.04      | +2.0        | +0.02        | steady → ~ (vol-level effect) | 0.0  | Neutral -2  |               |

_32 of 56 tickers had a fittable smile. Skew25 = how much more an out-of-the-money put costs than the matching out-of-the-money call, in vol points, at a constant 30-day tenor, re-derived from bid/ask mids (Yahoo's own IV field is not used). Positive = puts richer, the normal state — so read the *ranking*, not the level. Tilt is by sign: call-skewed = Skew/IV below 0; least put-skewed = 0 to 0.02; put-skewed above. Hedging = tonight's Skew/IV against the name's own previous 20 sessions (z = standard deviations from that average), net of the typical name's move tonight (the Board-wide line above): building when z is at least +1, easing at −1 or below, else steady (building also needs the 1d Skew25 change above zero); n/a until 10 prior sessions exist. It describes protection demand, not a price forecast. 1d = change since the name's previous session. A Hedging arrow marked ~ (vol-level effect) means Skew/IV and Skew25 moved in opposite directions: the ratio moved because ATM IV moved, not because put premium did._

## Mega-Cap Tech Skew

| Ticker   | Skew25 (vol pts)   | 90-110   | ATM IV %   | Skew/IV   | Rank     | Read           | Hedging   | z    | Flow        | Positioning   |
|:---------|:-------------------|:---------|:-----------|:----------|:---------|:---------------|:----------|:-----|:------------|:--------------|
| NVDA     | 4.9                | 5.3      | 50.0       | 0.10      | 9 of 32  | put-skewed     | steady →  | +0.8 | Neutral -3  |               |
| AAPL     | 4.9                | 8.0      | 25.6       | 0.19      | 3 of 32  | steep put skew | steady →  | +0.3 | Neutral -11 |               |
| AMZN     | 4.6                | 7.4      | 31.9       | 0.14      | 6 of 32  | steep put skew | steady →  | +1.0 | Neutral -1  |               |
| GOOGL    | 2.7                | 4.7      | 35.2       | 0.08      | 18 of 32 | put-skewed     | steady →  | +0.1 | Neutral +3  |               |
| TSLA     | 3.9                | 4.9      | 49.6       | 0.08      | 17 of 32 | put-skewed     | steady →  | -0.7 | Neutral -10 |               |
| AVGO     | 5.1                | 6.0      | 42.6       | 0.12      | 8 of 32  | steep put skew | steady →  | +0.9 | Neutral -8  |               |

_Mega-cap tech: 6 of 6 fitted · median Skew/IV 0.11 vs 0.08 for the other names · richer downside protection than the rest of the board · steepest: AAPL, AMZN, AVGO._ _Steep put skew = put-skewed and in the top quarter of the board (rank 8 or better of 32)._

_Flow = premium-weighted flow score: 100 × (bought calls + sold puts − sold calls − bought puts) ÷ total out-of-the-money premium, sides estimated from the last trade against bid/ask (a last trade outside the closing quote is left unsigned); Bull at +20 or more, Bear at −20 or less. Positioning: defensive = hedging building with Bear flow; speculative = hedging easing with Bull flow; blank otherwise. Positioning describes what is being hedged and flowed tonight. It is not a price forecast._

## Stretch & Reversal Watch (experimental)

| Watch                      | Tonight                                                                            | Flagged   | Backtest (before live)                                                            | Live since 2026-11-06                                                             | Vs similar-vol names           |
|:---------------------------|:-----------------------------------------------------------------------------------|:----------|:----------------------------------------------------------------------------------|:----------------------------------------------------------------------------------|:-------------------------------|
| hedging unwinding          | none                                                                               | 0 of 29   | 205 flags · +1.7% vs avg name · 60% beat it                                       | 27 flags, 12 distinct · +1.8% vs avg name · 58% beat it                           | +1.3% before live · -1.5% live |
| quiet rally (experimental) | EOSE (+9%, z 0.4, turnover 0.5×, not crowded, fade not yet active, 1d -4.2%)       | 1 of 33   | in-sample (frozen to 12-23): 171 distinct · -1.2% vs similar-vol (-2.5% to -0.1%) | since 2026-12-28: none resolved yet                                               | test: 0 of 40 live flags       |
| busy rally (experimental)  | none                                                                               | 0 of 33   | in-sample (frozen to 12-23): 77 distinct · +1.0% vs similar-vol (-0.7% to +2.7%)  | since 2026-12-28: none resolved yet                                               | no test set                    |
| washed out                 | none                                                                               | 0 of 29   | 118 flags · -0.1% vs avg name · 57% beat it (no edge so far)                      | 61 flags, 34 distinct · +3.1% vs avg name · 53% beat it                           | +0.2% before live · +2.4% live |
| puts closing               | CIFR (100% puts), SLV (93% puts), NVDA (81% puts), AVGO (77% puts), SMH (76% puts) | 8 of 42   | 858 flags · +0.7% vs avg name · 56% beat it (to 2026-11-16)                       | 152 flags, 56 distinct · +0.8% vs avg name · 55% beat it (counts from 2026-11-16) | +0.4% before live · -0.4% live |

_Records as of 2026-12-23 (the latest flag night whose 5-session outcome is known; a flag resolves 5 clean sessions later, bad snapshots skipped). Backtest records are frozen (records/prelive_frozen.json). Live: a name flagged again within 5 sessions counts once (distinct); the stats are over the distinct flags. Vs similar-vol names: the same distinct flags against the average of names within 20 percentile points of the same 20-session volatility; the weak tag is judged on these._

_Quiet / busy rally left out tonight: 0 stretched-up ETFs (too few similar-volatility peers to score) and 1 single stock with no turnover reading._

_Experimental, not proven. Hedging unwinding = tonight's Skew/IV at z -1.5 or lower against the name's own norm, net of the board (as the Hedging column): protection being sold off. Quiet rally / busy rally = a single stock up 5% or more over the last 5 sessions, with options turnover below / at or above 1.2× (both experimental; their in-sample record is every distinct flag before the live start, against names of similar volatility, with a night-resampled 95% interval; quiet rally is removed from the email if its first 40 live flags average zero or more, or if the interval of its first 160 is not wholly below zero); z = that move over its 20-session realised vol, sector-rel = against its sector ETF, turnover = 5-session options premium over its 60-session average, crowded = at least 2 of: least put-skewed, hedging easing (z −1 or lower), Bull flow; fade active = the first down night with a 10+ rank drop while z is 1.5 or more. Washed out = down 5% or more with hedging at z +2 or more on its own norm. Puts closing = the fifth of names where puts made up most of the out-of-the-money positions closed in the previous session (volume matched against the drop in open interest): protection taken off. The record columns score each past flag 5 sessions later against the average name that night (prices from the option chains' implied forwards). The backtest is in-sample: the thresholds were picked on that same history, so it flatters the flags; the live column counts only flags raised since this block was added and is the one that matters. If the live record does not hold up, the block goes. Not a price forecast._

## Research detectors (not promoted)

- BOUNCE SETUP: unwind after stress (fired 12-17; stress peak 12-10)
- Call-skewed breadth 0% of 28 names (60-session pct 16%), speculative 0% · SLV call-skewed 1 night (INVERTED); TLT (INFORMED-LIKE) · entering inverted: SLV · leaving inverted: IONQ

_Research only: these detectors are scored in reports/research/summary.md and reach the email only once their record passes the promotion rule (n ≥ 30 distinct events, CI clear of 0, same sign as before live). Setup readings are early by design; the trigger is the timing signal. Describes positioning, not a price forecast._

## Rank v2 (shadow, unproven)

_Shadow rank under test (docs/ranking-v2.md): trend with the volatility tilt removed, smoothed over ~3 sessions; flow has no weight (Flow% shown only). Stocks and ETFs are ranked separately. It replaces nothing until it passes the promotion rule fixed in advance. Describes positioning; not a price forecast._

**Single stocks**

| v2 (of 36)   | Ticker   | Strength rank   | Trend%   | Vol 20d   | Flow% (not used)   |
|:-------------|:---------|:----------------|:---------|:----------|:-------------------|
| 1            | NET      | 9               | 100      | 5.0%      | 30                 |
| 2            | RIOT     | 2               | 75       | 6.3%      | 92                 |
| 3            | SNDK     | 8               | 48       | 5.3%      | 74                 |
| 4            | MRVL     | 18              | 62       | 4.8%      | 47                 |
| 5            | AVGO     | 13              | 94       | 4.0%      | 26                 |
| 6            | CRWD     | 1               | 98       | 3.6%      | 75                 |
| 7            | TSLA     | 3               | 73       | 4.4%      | 70                 |
| 8            | ARM      | 46              | 50       | 5.4%      | 7                  |
| 9            | AMZN     | 12              | 91       | 1.7%      | 29                 |
| 10           | AAPL     | 6               | 89       | 1.4%      | 43                 |
| 11           | IONQ     | 23              | 36       | 8.2%      | 60                 |
| 12           | UNH      | 35              | 70       | 1.4%      | 19                 |
| 13           | TSM      | 26              | 59       | 3.0%      | 38                 |
| 14           | WULF     | 14              | 38       | 8.3%      | 74                 |
| 15           | QCOM     | 15              | 56       | 3.3%      | 57                 |
| 16           | RGTI     | 42              | 25       | 8.9%      | 45                 |
| 17           | CRWV     | 47              | 28       | 8.2%      | 24                 |
| 18           | SMCI     | 4               | 47       | 4.9%      | 87                 |
| 19           | INTC     | 30              | 44       | 4.4%      | 45                 |
| 20           | NVDA     | 16              | 31       | 4.2%      | 78                 |
| 21           | RKLB     | 48              | 27       | 5.2%      | 23                 |
| 22           | QBTS     | 50              | 14       | 8.5%      | 24                 |
| 23           | GOOGL    | 5               | 42       | 2.3%      | 85                 |
| 24           | MARA     | 17              | 16       | 8.0%      | 87                 |
| 25           | EOSE     | 41              | 9        | 9.9%      | 59                 |
| 26           | MSTR     | 37              | 22       | 6.5%      | 51                 |
| 27           | CIFR     | 32              | 12       | 8.6%      | 70                 |
| 28           | CLSK     | 43              | 11       | 8.9%      | 55                 |
| 29           | GOOG     | 28              | 39       | 2.3%      | 54                 |
| 30           | NFLX     | 45              | 34       | 1.9%      | 21                 |
| 31           | BABA     | 39              | 41       | 1.5%      | 34                 |
| 32           | COIN     | 34              | 19       | 5.2%      | 63                 |
| 33           | IREN     | 49              | 6        | 8.0%      | 39                 |
| 34           | OKLO     | 33              | 8        | 5.6%      | 73                 |
| 35           | SMR      | 19              | 2        | 5.9%      | 96                 |
| 36           | HIMS     | 31              | 5        | 3.1%      | 78                 |

**ETFs (ranked among ETFs only)**

| v2 (of 9)   | Ticker   | Strength rank   | Trend%   | Vol 20d   | Flow% (not used)   |
|:------------|:---------|:----------------|:---------|:----------|:-------------------|
| 1           | SPY      | 21              | 78       | 1.3%      | 27                 |
| 2           | QQQ      | 25              | 69       | 1.7%      | 31                 |
| 3           | SMH      | 40              | 55       | 3.4%      | 22                 |
| 4           | XLF      | 22              | 80       | 1.0%      | 23                 |
| 5           | ETHA     | 29              | 33       | 3.8%      | 57                 |
| 6           | IBIT     | 27              | 30       | 4.5%      | 63                 |
| 7           | GLD      | 20              | 45       | 1.4%      | 56                 |
| 8           | TLT      | 38              | 52       | 0.7%      | 24                 |
| 9           | SLV      | 24              | 23       | 2.9%      | 70                 |


---

# Flow Detail

## T4 — OTM Flow Summary (ranked by OTM Call/Put premium ratio)

|   Rank | Ticker   |   Premium Ratio |   Premium Ratio All |   Total Call Premium |   Total Put Premium |   Net Signed Premium |   Close Price | 1-Day Return   | 1-Week Return   | % Close to MA20   | % Close to MA50   | % Close to High   | % Close to Low   |   52 Week High |   52 Week Low |   MA20 | MA50   |
|-------:|:---------|----------------:|--------------------:|---------------------:|--------------------:|---------------------:|--------------:|:---------------|:----------------|:------------------|:------------------|:------------------|:-----------------|---------------:|--------------:|-------:|:-------|
|      1 | MARA     |            7.52 |                7.16 |            1,792,457 |             238,423 |           -1,447,292 |          4.46 | -0.22%         | -6.50%          | -6.91%            | -23.87%           | -72.85%           | 10.40%           |          16.43 |          4.04 |   4.79 | 5.86   |
|      2 | WULF     |            5.96 |                0.21 |            1,066,948 |             179,106 |              166,935 |          9.54 | -2.55%         | -8.97%          | -8.03%            | -15.19%           | -68.03%           | 15.50%           |          29.84 |          8.26 |  10.37 | 11.25  |
|      3 | GOOGL    |            5.33 |                0.53 |           67,830,123 |          12,717,397 |            2,345,329 |        281.25 | -0.28%         | -2.82%          | -0.12%            | -2.32%            | -31.17%           | 8.59%            |         408.61 |        259    | 281.59 | 287.92 |
|      4 | SMCI     |            4.08 |                2.96 |            3,617,474 |             885,620 |              -36,146 |         25.65 | -1.61%         | -6.39%          | 4.09%             | -4.45%            | -50.10%           | 31.67%           |          51.4  |         19.48 |  24.64 | 26.84  |
|      5 | SLV      |            3.61 |                1.9  |            4,723,732 |           1,309,758 |              325,544 |         38.03 | 4.42%          | 0.45%           | -2.37%            | -9.57%            | -65.37%           | 10.30%           |         109.83 |         34.48 |  38.95 | 42.05  |
|      6 | SNDK     |            3.57 |                0.46 |           28,016,139 |           7,853,654 |             -656,565 |         83.77 | -2.08%         | -4.06%          | -6.63%            | -21.46%           | -71.54%           | 174.66%          |         294.3  |         30.5  |  89.71 | 106.66 |
|      7 | CRWD     |            3.32 |                3.54 |           16,224,016 |           4,888,585 |            1,261,436 |        269.57 | -0.93%         | 4.86%           | 7.08%             | 11.52%            | -6.07%            | 214.62%          |         286.99 |         85.68 | 251.74 | 241.71 |
|      8 | NVDA     |            3.28 |                0.04 |           96,060,695 |          29,310,032 |           -3,318,675 |        134.85 | -1.33%         | -4.23%          | 0.13%             | -16.23%           | -44.59%           | 14.04%           |         243.37 |        118.25 | 134.68 | 160.98 |
|      9 | COIN     |            3.12 |                0.66 |           11,540,908 |           3,693,312 |              229,676 |         94.46 | 1.24%          | -3.84%          | -1.89%            | -19.84%           | -64.09%           | 11.52%           |         263.07 |         84.7  |  96.28 | 117.85 |
|     10 | TSLA     |            2.84 |                6.13 |          127,750,744 |          44,963,739 |          -17,698,934 |        389.99 | 0.63%          | -1.02%          | 2.70%             | 1.36%             | -14.91%           | 31.14%           |         458.34 |        297.38 | 379.74 | 384.74 |
|     11 | IBIT     |            2.52 |                1.02 |           15,641,952 |           6,204,313 |           -3,403,169 |         27.86 | 2.05%          | 4.46%           | 3.67%             | -20.00%           | -49.89%           | 15.99%           |          55.6  |         24.02 |  26.87 | 34.82  |
|     12 | QCOM     |            2.44 |                0.04 |            2,139,990 |             878,117 |             -131,505 |        158.28 | -1.31%         | -3.60%          | -1.16%            | -4.80%            | -39.10%           | 29.75%           |         259.92 |        121.99 | 160.14 | 166.25 |
|     13 | GLD      |            2.4  |                0.03 |           12,288,431 |           5,115,854 |              604,586 |        326.88 | 1.44%          | -1.34%          | -2.75%            | -5.87%            | -35.87%           | 4.12%            |         509.7  |        313.96 | 336.11 | 347.27 |
|     14 | IONQ     |            2.37 |                1.48 |            2,744,327 |           1,160,073 |            1,257,072 |         32.49 | -4.22%         | 4.10%           | 2.14%             | 8.66%             | -55.89%           | 60.21%           |          73.65 |         20.28 |  31.81 | 29.90  |
|     15 | GOOG     |            1.98 |                0.12 |            8,086,481 |           4,083,108 |              220,108 |        277.68 | -0.26%         | -2.74%          | 0.01%             | -2.53%            | -31.35%           | 8.54%            |         404.47 |        255.82 | 277.66 | 284.88 |
|     16 | MRVL     |            1.97 |                0.09 |            7,040,255 |           3,581,901 |           -1,346,325 |        155.54 | -1.53%         | -5.49%          | -1.53%            | -6.04%            | -52.85%           | 120.03%          |         329.88 |         70.69 | 157.96 | 165.54 |
|     17 | SPCX     |            1.94 |                3.42 |           28,559,846 |          14,688,336 |              814,291 |        152.34 | 0.89%          | -1.66%          | 3.97%             | 7.27%             | -32.49%           | 45.32%           |         225.64 |        104.83 | 146.52 | 142.02 |
|     18 | MSTR     |            1.78 |                2.6  |           26,041,451 |          14,670,032 |              628,860 |         64.1  | 2.69%          | 4.38%           | 2.86%             | -31.50%           | -67.46%           | 24.10%           |         197    |         51.65 |  62.32 | 93.57  |
|     19 | INTC     |            1.69 |                1.29 |           11,622,125 |           6,860,304 |           -1,181,748 |         55.52 | -1.86%         | -4.28%          | -1.86%            | -10.55%           | -61.00%           | 47.03%           |         142.35 |         37.76 |  56.57 | 62.07  |
|     20 | IREN     |            1.59 |                1.1  |            3,540,855 |           2,224,393 |              773,873 |         12.63 | -3.14%         | -0.16%          | -5.22%            | -26.47%           | -82.14%           | 14.09%           |          70.71 |         11.07 |  13.33 | 17.18  |
|     21 | TSM      |            1.56 |                0.07 |            9,729,212 |           6,230,498 |             -908,749 |        339.09 | -0.67%         | -3.08%          | -1.28%            | -8.31%            | -30.44%           | 8.79%            |         487.47 |        311.7  | 343.49 | 369.82 |
|     22 | NET      |            1.52 |                4.78 |            5,291,386 |           3,472,961 |           -1,232,175 |        410.41 | -1.58%         | 3.80%           | 10.50%            | 25.11%            | -4.14%            | 158.40%          |         428.15 |        158.83 | 371.4  | 328.04 |
|     23 | BABA     |            1.34 |                0.01 |            2,143,736 |           1,602,860 |              139,889 |         82.19 | 0.75%          | -3.44%          | -2.90%            | -9.85%            | -54.62%           | 1.52%            |         181.1  |         80.96 |  84.65 | 91.17  |
|     24 | AAPL     |            1.32 |                1.04 |           21,284,354 |          16,156,530 |           -4,242,748 |        337.33 | -0.78%         | -1.49%          | -1.05%            | -2.40%            | -6.51%            | 38.58%           |         360.83 |        243.42 | 340.91 | 345.62 |
|     25 | AVGO     |            1.19 |                0.68 |           20,111,015 |          16,942,742 |           -2,803,084 |        386.85 | -1.74%         | -3.20%          | 6.25%             | 12.81%            | -21.85%           | 39.15%           |         495    |        278    | 364.08 | 342.93 |
|     26 | AMZN     |            1.13 |                4.74 |           20,235,469 |          17,930,683 |             -191,365 |        270.02 | -0.67%         | -1.18%          | 2.95%             | 4.30%             | -5.98%            | 37.77%           |         287.2  |        196    | 262.29 | 258.90 |
|     27 | NFLX     |            1.09 |                1.49 |            4,065,714 |           3,737,160 |              101,933 |         62.34 | 0.10%          | -3.72%          | 1.66%             | 0.87%             | -42.78%           | 10.22%           |         108.95 |         56.56 |  61.32 | 61.80  |
|     28 | UNH      |            1.01 |                0.15 |            2,014,673 |           1,998,951 |             -550,035 |        350.1  | 0.17%          | 1.09%           | -0.03%            | -5.86%            | -24.16%           | 36.77%           |         461.62 |        255.97 | 350.19 | 371.90 |
|     29 | ANT      |            0.94 |                0.58 |           66,155,334 |          70,162,753 |            8,509,534 |        144.7  | -5.65%         | -5.37%          | 6.75%             | N/A               | -10.61%           | 95.94%           |         161.87 |         73.85 | 135.56 | N/A    |
|     30 | CRWV     |            0.83 |                0.02 |            4,766,160 |           5,741,478 |              639,115 |         51.57 | -4.18%         | -7.48%          | 3.25%             | 1.67%             | -62.70%           | 37.89%           |         138.25 |         37.4  |  49.95 | 50.72  |
|     31 | QQQ      |            0.66 |                1.77 |          168,336,526 |         253,795,906 |           72,035,490 |        662.52 | -1.06%         | -2.18%          | 0.53%             | -0.98%            | -13.15%           | 19.24%           |         762.86 |        555.6  | 659.03 | 669.08 |
|     32 | TLT      |            0.64 |                0.05 |            7,448,629 |          11,629,848 |             -157,311 |         77.79 | -1.74%         | -2.63%          | -3.28%            | -3.72%            | -14.38%           | 1.78%            |          90.86 |         76.43 |  80.43 | 80.79  |
|     33 | SPY      |            0.63 |                1.25 |          167,530,244 |         266,898,678 |           82,297,672 |        723.41 | -0.85%         | -1.50%          | 0.21%             | -1.68%            | -7.45%            | 14.96%           |         781.62 |        629.28 | 721.89 | 735.76 |
|     34 | XLF      |            0.62 |                0.31 |              451,943 |             729,599 |              121,295 |         54.9  | -0.96%         | -1.12%          | -0.52%            | -2.40%            | -8.56%            | 15.17%           |          60.04 |         47.67 |  55.19 | 56.25  |
|     35 | ARM      |            0.58 |                0.01 |            1,368,317 |           2,344,979 |             -109,388 |        171.56 | -2.19%         | -8.55%          | -0.72%            | -6.60%            | -62.10%           | 71.53%           |         452.7  |        100.02 | 172.8  | 183.68 |
|     36 | SMH      |            0.5  |                0.02 |            9,729,301 |          19,623,391 |           -3,651,093 |        431.04 | -1.40%         | -4.57%          | -2.06%            | -7.98%            | -35.84%           | 19.78%           |         671.83 |        359.86 | 440.12 | 468.41 |
|     37 | XLU      |            0.11 |                0.1  |               70,582 |             617,255 |               -3,051 |         42.62 | -0.88%         | -1.68%          | -1.21%            | -1.52%            | -10.84%           | 9.20%            |          47.8  |         39.03 |  43.14 | 43.28  |
|     38 | ^VIX     |            0.08 |                1.58 |           47,910,542 |           4,037,802 |                    0 |         17.69 | 5.17%          | 12.82%          | -10.95%           | -16.66%           | -55.81%           | 28.19%           |          40.03 |         13.8  |  19.87 | 21.23  |

## T2 — Premium Ratio Leaderboard (all strikes, call subtotal ≥ $1,000,000)

|   Rank | Ticker   |   Premium Ratio |   Call Volume |   Call Premium |   Put Volume |   Put Premium |
|-------:|:---------|----------------:|--------------:|---------------:|-------------:|--------------:|
|      1 | MARA     |            7.16 |        88,790 |      1,369,090 |       19,234 |       191,114 |
|      2 | TSLA     |            6.13 |       244,761 |    102,452,870 |       22,569 |    16,714,262 |
|      3 | NET      |            4.78 |         1,218 |      6,577,650 |        1,690 |     1,375,380 |
|      4 | AMZN     |            4.74 |        13,043 |     30,946,483 |        8,197 |     6,525,101 |
|      5 | CRWD     |            3.54 |         3,277 |      5,753,504 |        1,977 |     1,627,367 |
|      6 | SPCX     |            3.42 |       112,558 |     28,195,997 |        6,240 |     8,236,581 |
|      7 | SMCI     |            2.96 |        60,560 |      2,639,295 |       10,718 |       891,675 |
|      8 | MSTR     |            2.6  |        68,152 |     58,815,076 |       14,733 |    22,649,489 |
|      9 | SLV      |            1.9  |        10,487 |      1,984,727 |       12,697 |     1,043,492 |
|     10 | QQQ      |            1.77 |     1,014,257 |    212,066,791 |      236,079 |   120,018,885 |
|     11 | ^VIX     |            1.58 |       235,449 |     22,337,523 |      115,343 |    14,099,667 |
|     12 | NFLX     |            1.49 |        26,538 |      2,173,690 |        7,877 |     1,462,149 |
|     13 | IONQ     |            1.48 |         7,045 |      1,913,846 |       11,580 |     1,293,349 |
|     14 | INTC     |            1.29 |        48,439 |      6,054,611 |       35,490 |     4,696,600 |
|     15 | SPY      |            1.25 |     1,120,861 |    307,365,841 |    1,007,849 |   246,783,305 |
|     16 | IREN     |            1.1  |        27,454 |      2,180,688 |       30,566 |     1,979,792 |
|     17 | AAPL     |            1.04 |        11,865 |     11,859,541 |       68,699 |    11,420,732 |
|     18 | IBIT     |            1.02 |        67,816 |      6,294,730 |       75,559 |     6,159,918 |
|     19 | AVGO     |            0.68 |         5,449 |      6,001,105 |       18,588 |     8,838,537 |
|     20 | COIN     |            0.66 |        22,231 |      6,171,944 |        9,152 |     9,375,812 |
|     21 | ANT      |            0.58 |        49,654 |     20,500,551 |       53,309 |    35,284,028 |
|     22 | GOOGL    |            0.53 |       142,492 |     56,553,589 |       14,460 |   106,005,315 |
|     23 | SNDK     |            0.46 |        18,311 |     14,230,012 |        3,417 |    30,884,370 |
|     24 | XLF      |            0.31 |         7,882 |      1,535,777 |      108,980 |     4,926,103 |
|     25 | GOOG     |            0.12 |         9,562 |      4,097,357 |        5,765 |    33,037,534 |
|     26 | MRVL     |            0.09 |        10,503 |      6,776,686 |        7,872 |    77,381,797 |
|     27 | TSM      |            0.07 |         4,912 |      3,723,275 |        4,780 |    57,216,260 |
|     28 | TLT      |            0.05 |        99,175 |      3,193,576 |       59,324 |    60,916,200 |
|     29 | QCOM     |            0.04 |         5,126 |      1,330,330 |        7,217 |    30,110,115 |
|     29 | NVDA     |            0.04 |       167,844 |     27,488,940 |      107,611 |   618,472,769 |
|     31 | GLD      |            0.03 |         4,831 |      3,292,736 |       13,886 |   121,062,005 |
|     32 | CRWV     |            0.02 |         5,941 |      1,509,870 |       16,497 |    69,725,315 |
|     32 | SMH      |            0.02 |         4,944 |      5,772,521 |       21,981 |   316,463,235 |
|     34 | BABA     |            0.01 |         4,902 |      1,283,679 |       26,626 |   107,362,904 |

## T1 — Top 4 Premiums per Ticker (rows ≥ $250,000)

| Ticker   | Call Contract        |   Call Volume |   Call Premium | Put Contract         |   Put Volume |   Put Premium |
|:---------|:---------------------|--------------:|---------------:|:---------------------|-------------:|--------------:|
| AAPL     | AAPL270219C00190000  |           225 |      3,310,875 | AAPL270104P00415000  |          544 |     4,238,848 |
| AAPL     | AAPL270115C00190000  |           225 |      3,299,625 | AAPL261231P00340000  |       11,446 |     3,033,190 |
| AAPL     | AAPL270115C00250000  |           323 |      2,842,077 | AAPL261231P00337500  |       54,323 |     2,390,212 |
| AAPL     | AAPL261231C00335000  |        11,092 |      2,406,964 | AAPL270115P00340000  |        2,386 |     1,758,482 |
| AI       | AI270115C00004500    |         9,182 |        303,006 | AI270115P00007500    |          299 |        84,617 |
| AMZN     | AMZN270219C00250000  |         3,778 |     11,020,426 | AMZN270115P00325000  |          334 |     1,847,354 |
| AMZN     | AMZN270219C00255000  |         3,827 |      9,571,327 | AMZN270219P00235000  |        4,388 |     1,711,320 |
| AMZN     | AMZN270219C00260000  |         2,565 |      5,499,360 | AMZN270205P00270000  |        1,176 |     1,511,160 |
| AMZN     | AMZN270205C00265000  |         2,873 |      4,855,370 | AMZN270115P00270000  |        2,299 |     1,455,267 |
| ANT      | ANT270115C00150000   |         9,982 |      5,989,200 | ANT261231P00150000   |       23,497 |    12,453,410 |
| ANT      | ANT270219C00150000   |         4,140 |      5,266,080 | ANT270108P00145000   |       15,477 |     9,131,430 |
| ANT      | ANT261231C00143000   |        27,767 |      4,803,691 | ANT270108P00150000   |        9,238 |     8,092,488 |
| ANT      | ANT270108C00145000   |         7,765 |      4,441,580 | ANT270115P00150000   |        5,097 |     5,606,700 |
| ARM      | ARM270219C00200000   |           283 |        258,945 | ARM270115P00360000   |        3,783 |    71,555,445 |
| ARM      | ARM270115C00155000   |           123 |        239,235 | ARM270115P00420000   |        1,153 |    28,744,290 |
| ARM      | ARM270205C00195000   |           125 |        101,125 | ARM270115P00250000   |        1,255 |     9,901,950 |
| ARM      | ARM270115C00175000   |           105 |         84,000 | ARM270115P00260000   |          662 |     5,911,660 |
| AVGO     | AVGO270115C00370000  |           808 |      1,963,440 | AVGO270219P00370000  |        2,847 |     4,782,960 |
| AVGO     | AVGO270108C00395000  |         2,738 |      1,615,420 | AVGO261231P00390000  |        4,848 |     1,764,672 |
| AVGO     | AVGO270219C00400000  |           681 |      1,304,115 | AVGO261231P00387500  |        9,837 |     1,229,625 |
| AVGO     | AVGO270108C00387500  |         1,222 |      1,118,130 | AVGO270115P00380000  |        1,056 |     1,061,280 |
| BABA     | BABA270219C00090000  |         1,948 |        562,972 | BABA270115P00120000  |       11,064 |    42,541,080 |
| BABA     | BABA270219C00080000  |           551 |        375,782 | BABA270115P00130000  |        6,898 |    33,441,504 |
| BABA     | BABA270115C00082500  |           648 |        178,200 | BABA270115P00115000  |        6,568 |    22,199,840 |
| BABA     | BABA270108C00085000  |         1,755 |        166,725 | BABA270115P00125000  |        2,096 |     9,180,480 |
| CIFR     | CIFR270129C00006000  |         5,310 |        477,900 | CIFR261231P00007500  |        1,111 |       134,431 |
| COIN     | COIN270122C00105000  |        10,481 |      2,966,123 | COIN270115P00135000  |          897 |     3,668,730 |
| COIN     | COIN270108C00097000  |         4,648 |      1,287,496 | COIN270115P00140000  |          751 |     3,443,335 |
| COIN     | COIN270108C00098000  |         4,655 |      1,098,580 | COIN270108P00095000  |        3,349 |     1,349,647 |
| COIN     | COIN270108C00096000  |         2,447 |        819,745 | COIN270108P00091000  |        4,155 |       914,100 |
| CRWD     | CRWD270129C00270000  |         1,065 |      1,938,300 | CRWD270219P00270000  |          210 |       472,500 |
| CRWD     | CRWD270108C00275000  |         2,004 |      1,372,740 | CRWD270108P00255000  |        1,205 |       409,700 |
| CRWD     | CRWD270115C00175000  |           128 |      1,227,264 | CRWD270108P00270000  |          433 |       400,092 |
| CRWD     | CRWD270115C00115000  |            80 |      1,215,200 | CRWD270129P00285000  |          129 |       345,075 |
| CRWV     | CRWV270219C00060000  |         1,270 |        482,600 | CRWV270115P00100000  |        6,314 |    30,559,760 |
| CRWV     | CRWV270108C00053000  |         1,986 |        389,256 | CRWV270115P00110000  |        3,174 |    18,536,160 |
| CRWV     | CRWV270115C00055000  |         1,406 |        323,380 | CRWV270115P00080000  |        6,017 |    17,058,195 |
| CRWV     | CRWV270108C00052000  |         1,279 |        314,634 | CRWV270115P00087500  |          992 |     3,571,200 |
| GLD      | GLD270219C00345000   |         2,251 |      1,463,150 | GLD270115P00425000   |        6,279 |    61,283,040 |
| GLD      | GLD270115C00328000   |         1,083 |        724,527 | GLD270115P00400000   |        5,669 |    41,213,630 |
| GLD      | GLD261231C00315000   |           423 |        556,245 | GLD270115P00475000   |          675 |     9,983,250 |
| GLD      | GLD270129C00340000   |         1,074 |        548,814 | GLD270115P00395000   |        1,263 |     8,582,085 |
| GOOG     | GOOG261231C00275000  |         7,038 |      1,900,260 | GOOG270115P00330000  |        1,811 |     9,625,465 |
| GOOG     | GOOG270108C00275000  |         1,313 |        919,100 | GOOG270115P00335000  |        1,497 |     8,734,995 |
| GOOG     | GOOG270108C00260000  |           401 |        708,567 | GOOG270115P00325000  |        1,658 |     8,021,404 |
| GOOG     | GOOG270219C00305000  |           810 |        569,430 | GOOG270115P00360000  |          799 |     6,655,670 |
| GOOGL    | GOOGL270219C00315000 |        70,234 |     39,682,210 | GOOGL270115P00360000 |        4,683 |    37,323,510 |
| GOOGL    | GOOGL270115C00300000 |        65,569 |     10,950,023 | GOOGL270115P00370000 |        3,267 |    29,353,995 |
| GOOGL    | GOOGL270115C00280000 |         4,398 |      3,689,922 | GOOGL270115P00350000 |        3,590 |    25,040,250 |
| GOOGL    | GOOGL270219C00300000 |         2,291 |      2,231,434 | GOOGL270115P00330000 |        2,920 |    14,287,560 |
| IBIT     | IBIT270219C00031000  |        15,539 |      1,693,751 | IBIT270108P00027000  |       48,249 |     2,894,940 |
| IBIT     | IBIT270219C00032000  |        18,517 |      1,610,979 | IBIT261231P00028500  |       21,722 |     1,433,652 |
| IBIT     | IBIT270219C00030000  |        10,789 |      1,542,827 | IBIT270219P00029000  |        3,431 |       946,956 |
| IBIT     | IBIT270219C00033000  |        22,971 |      1,447,173 | IBIT270219P00031000  |        2,157 |       884,370 |
| INTC     | INTC270115C00059000  |        17,792 |      2,811,136 | INTC261231P00058000  |        6,742 |     1,618,080 |
| INTC     | INTC270108C00058000  |        12,137 |      1,322,933 | INTC270115P00055000  |        4,554 |     1,193,148 |
| INTC     | INTC270108C00060000  |        16,351 |      1,013,762 | INTC261231P00056000  |       22,127 |     1,039,969 |
| INTC     | INTC270219C00060000  |         2,159 |        906,780 | INTC261231P00059000  |        2,067 |       845,403 |
| IONQ     | IONQ270108C00033000  |         4,271 |        597,940 | IONQ270108P00033000  |        2,624 |       477,568 |
| IONQ     | IONQ270219C00035000  |         1,751 |        577,830 | IONQ270108P00031500  |        2,897 |       330,258 |
| IONQ     | IONQ270122C00026000  |           511 |        378,140 | IONQ261231P00033000  |        5,502 |       330,120 |
| IONQ     | IONQ261231C00025500  |           512 |        359,936 | IONQ270219P00030000  |          557 |       155,403 |
| IREN     | IREN270108C00013000  |        11,311 |        678,660 | IREN270115P00012000  |       10,208 |       796,224 |
| IREN     | IREN270115C00013000  |         5,259 |        504,864 | IREN261231P00013000  |       12,076 |       434,736 |
| IREN     | IREN270122C00012000  |         3,024 |        501,984 | IREN270108P00013000  |        4,830 |       434,700 |
| IREN     | IREN270115C00014000  |         7,860 |        495,180 | IREN261231P00013500  |        3,452 |       314,132 |
| MARA     | MARA270108C00004500  |        43,918 |      1,010,114 | MARA270122P00003500  |        9,004 |        99,044 |
| MARA     | MARA270108C00005000  |        44,872 |        358,976 | MARA261231P00004500  |       10,230 |        92,070 |
| MRVL     | MRVL270108C00135000  |         1,402 |      2,885,316 | MRVL270115P00280000  |        2,273 |    28,016,998 |
| MRVL     | MRVL270108C00160000  |         4,043 |      1,536,340 | MRVL270115P00260000  |        2,235 |    23,489,850 |
| MRVL     | MRVL261231C00140000  |           807 |      1,271,025 | MRVL270115P00250000  |        1,465 |    13,624,500 |
| MRVL     | MRVL270108C00165000  |         4,251 |      1,084,005 | MRVL270115P00220000  |        1,899 |    12,250,449 |
| MSTR     | MSTR270108C00020000  |         6,039 |     26,499,132 | MSTR270115P00150000  |        1,076 |     9,258,980 |
| MSTR     | MSTR261231C00027000  |         6,255 |     23,018,400 | MSTR270115P00140000  |          750 |     5,703,750 |
| MSTR     | MSTR270108C00070000  |        40,543 |      5,392,219 | MSTR270108P00064000  |       12,582 |     4,240,134 |
| MSTR     | MSTR270108C00066000  |        15,315 |      3,905,325 | MSTR270115P00170000  |          325 |     3,446,625 |
| NET      | NET270122C00380000   |           830 |      3,444,500 | NET270108P00395000   |          654 |       467,610 |
| NET      | NET270108C00185000   |            50 |      1,152,300 | NET270108P00390000   |          631 |       355,884 |
| NET      | NET270122C00390000   |           288 |      1,015,200 | NET270115P00392500   |          274 |       307,702 |
| NET      | NET270108C00220000   |            50 |        965,650 | NET270108P00420000   |          131 |       244,184 |
| NFLX     | NFLX270108C00063000  |         6,498 |        617,310 | NFLX270122P00060000  |        1,939 |       455,665 |
| NFLX     | NFLX270115C00062000  |         2,787 |        557,400 | NFLX270219P00052500  |        3,678 |       367,800 |
| NFLX     | NFLX261231C00062000  |        15,445 |        556,020 | NFLX270219P00057500  |        1,518 |       323,334 |
| NFLX     | NFLX270122C00065000  |         1,808 |        442,960 | NFLX270219P00062500  |          742 |       315,350 |
| NVDA     | NVDA261231C00134000  |        92,771 |      8,256,619 | NVDA270115P00190000  |       37,595 |   207,712,375 |
| NVDA     | NVDA270219C00150000  |        17,089 |      7,860,940 | NVDA270115P00200000  |       26,322 |   171,751,050 |
| NVDA     | NVDA270108C00139000  |        26,441 |      6,292,958 | NVDA270115P00185000  |       24,801 |   125,840,274 |
| NVDA     | NVDA270104C00135000  |        31,543 |      5,078,423 | NVDA270115P00195000  |       18,893 |   113,169,070 |
| QBTS     | QBTS270115C00001000  |            49 |         36,162 | QBTS270115P00010000  |        3,194 |       565,338 |
| QCOM     | QCOM270108C00162500  |         2,365 |        541,585 | QCOM270115P00200000  |        3,695 |    15,833,075 |
| QCOM     | QCOM270108C00167500  |         2,555 |        344,925 | QCOM270115P00195000  |        3,043 |    11,517,755 |
| QCOM     | QCOM270219C00140000  |           100 |        235,000 | QCOM270115P00210000  |          404 |     2,137,160 |
| QCOM     | QCOM270219C00145000  |           106 |        208,820 | QCOM270115P00240000  |           75 |       622,125 |
| QQQ      | QQQ261231C00660000   |       409,244 |     84,713,508 | QQQ261231P00665000   |      142,141 |    38,804,493 |
| QQQ      | QQQ261231C00659000   |       181,984 |     50,955,520 | QQQ261231P00666000   |       86,130 |    32,901,660 |
| QQQ      | QQQ261231C00661000   |       334,239 |     39,105,963 | QQQ270115P00730000   |        4,148 |    27,974,112 |
| QQQ      | QQQ261231C00658000   |        88,790 |     37,291,800 | QQQ270115P00720000   |        3,660 |    20,338,620 |
| RKLB     | RKLB261231C00048000  |         1,302 |        449,190 | RKLB270115P00165000  |          471 |     5,284,620 |
| RKLB     | RKLB270219C00055000  |           315 |        141,750 | RKLB270115P00130000  |          153 |     1,186,515 |
| RKLB     | RKLB270115C00055000  |           787 |        140,086 | RKLB270115P00090000  |          170 |       630,700 |
| RKLB     | RKLB270115C00052000  |           427 |        128,100 | RKLB270115P00135000  |           75 |       615,750 |
| SLV      | SLV270219C00040000   |         3,225 |        622,425 | SLV261231P00038500   |        8,785 |       325,045 |
| SLV      | SLV270219C00026000   |           415 |        511,695 | SLV261231P00039000   |        3,334 |       310,062 |
| SLV      | SLV270115C00040000   |         6,379 |        491,183 | SLV270219P00045000   |          279 |       205,065 |
| SLV      | SLV270219C00031000   |           468 |        359,424 | SLV270115P00045000   |          299 |       203,320 |
| SMCI     | SMCI270108C00026500  |        30,385 |      2,035,795 | SMCI270115P00031000  |        1,003 |       551,650 |
| SMCI     | SMCI270108C00028500  |        30,175 |        603,500 | SMCI261231P00026000  |        9,715 |       340,025 |
| SMH      | SMH270219C00435000   |         1,103 |      2,924,053 | SMH270115P00580000   |       14,162 |   208,478,802 |
| SMH      | SMH270106C00430000   |         1,621 |      1,329,220 | SMH270115P00595000   |        2,950 |    47,834,250 |
| SMH      | SMH270115C00450000   |         1,134 |        793,800 | SMH270115P00550000   |        2,761 |    32,588,083 |
| SMH      | SMH270108C00440000   |         1,086 |        725,448 | SMH270115P00560000   |        2,108 |    27,562,100 |
| SNDK     | SNDK270219C00090000  |         8,874 |      8,013,222 | SNDK270115P00168750  |        1,327 |    11,332,580 |
| SNDK     | SNDK270219C00092500  |         5,100 |      4,131,000 | SNDK270115P00200000  |          766 |     8,923,900 |
| SNDK     | SNDK270219C00095000  |         1,456 |      1,077,440 | SNDK270115P00156250  |          775 |     5,626,500 |
| SNDK     | SNDK270108C00085000  |         2,881 |      1,008,350 | SNDK270115P00175000  |          549 |     5,001,390 |
| SPCX     | SPCX261231C00150000  |        66,339 |     15,390,648 | SPCX270115P00200000  |          543 |     2,598,255 |
| SPCX     | SPCX261231C00149000  |        13,632 |      4,553,088 | SPCX270115P00170000  |        1,344 |     2,478,336 |
| SPCX     | SPCX270104C00152500  |        23,692 |      4,454,096 | SPCX270115P00150000  |        3,897 |     1,675,710 |
| SPCX     | SPCX270115C00155000  |         8,895 |      3,798,165 | SPCX270115P00185000  |          456 |     1,484,280 |
| SPY      | SPY261231C00460000   |         5,637 |    148,174,182 | SPY261231P00725000   |      353,819 |    83,147,465 |
| SPY      | SPY261231C00720000   |       234,333 |     62,098,245 | SPY261231P00726000   |      205,992 |    67,977,360 |
| SPY      | SPY261231C00721000   |       376,926 |     61,815,864 | SPY261231P00727000   |      120,574 |    51,123,376 |
| SPY      | SPY261231C00722000   |       503,965 |     35,277,550 | SPY261231P00724000   |      327,464 |    44,535,104 |
| TLT      | TLT270122C00079500   |        30,567 |      1,039,278 | TLT270115P00090000   |       20,035 |    24,242,350 |
| TLT      | TLT270108C00078000   |        16,684 |        817,516 | TLT270115P00085000   |       20,037 |    14,226,270 |
| TLT      | TLT270219C00079000   |         8,170 |        767,980 | TLT270115P00087000   |       13,212 |    12,088,980 |
| TLT      | TLT270129C00082000   |        43,754 |        568,802 | TLT270115P00095000   |        6,040 |    10,358,600 |
| TSLA     | TSLA270115C00005000  |           915 |     34,864,245 | TSLA270104P00390000  |        7,894 |     4,862,704 |
| TSLA     | TSLA261231C00385000  |        69,085 |     30,742,825 | TSLA270104P00385000  |       11,058 |     4,434,258 |
| TSLA     | TSLA261231C00387500  |       162,210 |     24,169,290 | TSLA270129P00385000  |        1,949 |     3,781,060 |
| TSLA     | TSLA270108C00390000  |        12,551 |     12,676,510 | TSLA270129P00390000  |        1,668 |     3,636,240 |
| TSM      | TSM270108C00347500   |         2,730 |      1,228,500 | TSM270115P00460000   |        1,614 |    19,626,240 |
| TSM      | TSM270115C00200000   |            85 |      1,182,520 | TSM270115P00450000   |        1,658 |    18,470,120 |
| TSM      | TSM270115C00350000   |           823 |        662,515 | TSM270115P00500000   |          744 |    12,049,080 |
| TSM      | TSM270108C00345000   |         1,274 |        649,740 | TSM270115P00430000   |          764 |     7,070,820 |
| UNH      | UNH261231C00250000   |            37 |        366,485 | UNH270115P00380000   |        1,169 |     3,892,770 |
| UNH      | UNH270115C00350000   |           257 |        309,685 | UNH270108P00365000   |        1,152 |     1,900,800 |
| UNH      | UNH270115C00375000   |           777 |        252,525 | UNH270115P00400000   |           81 |       418,365 |
| WULF     | WULF270115C00011000  |        17,723 |        549,413 | WULF270115P00011000  |       15,800 |     2,749,200 |
| WULF     | WULF270108C00010000  |         5,098 |        173,332 | WULF261231P00011000  |        5,000 |       765,000 |
| XLF      | XLF270115C00053000   |         2,826 |        621,720 | XLF261231P00055500   |       40,282 |     2,376,638 |
| XLF      | XLF270115C00054000   |         3,123 |        437,220 | XLF261231P00056500   |       10,004 |     1,760,704 |
| XLF      | XLF270129C00054000   |         1,504 |        260,192 | XLF270115P00054000   |        9,673 |       396,593 |
| XLF      | XLF270115C00050000   |           429 |        216,645 | XLF261231P00055000   |       49,021 |       392,168 |
| XLU      | XLU270115C00030000   |            30 |         38,430 | XLU270219P00041000   |       10,050 |       391,950 |
| ^VIX     | VIX270217C00035000   |       114,771 |      7,804,428 | VIX270120P00018000   |       64,670 |     4,656,240 |
| ^VIX     | VIX270120C00019500   |        58,455 |      7,482,240 | VIX270120P00019000   |       26,378 |     3,640,164 |
| ^VIX     | VIX270120C00018500   |        23,492 |      3,758,720 | VIX270217P00019500   |       14,261 |     2,923,505 |
| ^VIX     | VIX270217C00030000   |        38,731 |      3,292,135 | VIX270120P00021000   |       10,034 |     2,879,758 |

## T3 — Top 3 OTM Premiums per Ticker (rows ≥ $250,000)

| Ticker   | Call Contract        |   Call Volume |   Call Premium | Put Contract         |   Put Volume |   Put Premium |
|:---------|:---------------------|--------------:|---------------:|:---------------------|-------------:|--------------:|
| AAPL     | AAPL270108C00340000  |         5,095 |      1,630,400 | AAPL270115P00330000  |        4,942 |     1,754,410 |
| AAPL     | AAPL270115C00340000  |         2,988 |      1,494,000 | AAPL270104P00335000  |       11,663 |     1,539,516 |
| AAPL     | AAPL270115C00337500  |         2,309 |      1,466,215 | AAPL270219P00330000  |          915 |       936,045 |
| AMZN     | AMZN270219C00285000  |         3,121 |      2,933,740 | AMZN270219P00235000  |        4,388 |     1,711,320 |
| AMZN     | AMZN270108C00272500  |         6,326 |      2,182,470 | AMZN270205P00270000  |        1,176 |     1,511,160 |
| AMZN     | AMZN270219C00300000  |         3,475 |      1,713,175 | AMZN270115P00270000  |        2,299 |     1,455,267 |
| ANT      | ANT270115C00150000   |         9,982 |      5,989,200 | ANT270108P00140000   |       14,020 |     5,187,400 |
| ANT      | ANT270219C00150000   |         4,140 |      5,266,080 | ANT270115P00140000   |        8,192 |     4,669,440 |
| ANT      | ANT270108C00145000   |         7,765 |      4,441,580 | ANT270115P00135000   |        9,890 |     4,005,450 |
| ARM      | ARM270219C00200000   |           283 |        258,945 | ARM270219P00170000   |          237 |       438,450 |
| ARM      | ARM270205C00195000   |           125 |        101,125 | ARM270108P00170000   |          540 |       310,500 |
| AVGO     | AVGO270108C00395000  |         2,738 |      1,615,420 | AVGO270219P00370000  |        2,847 |     4,782,960 |
| AVGO     | AVGO270219C00400000  |           681 |      1,304,115 | AVGO270115P00380000  |        1,056 |     1,061,280 |
| AVGO     | AVGO270108C00387500  |         1,222 |      1,118,130 | AVGO270219P00310000  |        2,681 |       991,970 |
| BABA     | BABA270219C00090000  |         1,948 |        562,972 | BABA270108P00080000  |        3,714 |       382,542 |
| COIN     | COIN270122C00105000  |        10,481 |      2,966,123 | COIN270108P00091000  |        4,155 |       914,100 |
| COIN     | COIN270108C00097000  |         4,648 |      1,287,496 | COIN270115P00092500  |        1,084 |       501,892 |
| COIN     | COIN270108C00098000  |         4,655 |      1,098,580 | COIN270108P00092000  |        1,729 |       449,540 |
| CRWD     | CRWD270129C00270000  |         1,065 |      1,938,300 | CRWD270108P00255000  |        1,205 |       409,700 |
| CRWD     | CRWD270108C00275000  |         2,004 |      1,372,740 | CRWD270115P00250000  |          580 |       293,480 |
| CRWD     | CRWD270219C00280000  |           514 |      1,004,356 | CRWD270115P00260000  |          347 |       291,480 |
| CRWV     | CRWV270219C00060000  |         1,270 |        482,600 | CRWV270115P00050000  |        3,107 |       894,816 |
| CRWV     | CRWV270108C00053000  |         1,986 |        389,256 | CRWV270108P00050000  |        3,355 |       573,705 |
| CRWV     | CRWV270115C00055000  |         1,406 |        323,380 | CRWV270219P00050000  |          840 |       495,600 |
| GLD      | GLD270219C00345000   |         2,251 |      1,463,150 | GLD270115P00325000   |        1,002 |       556,110 |
| GLD      | GLD270115C00328000   |         1,083 |        724,527 | GLD270115P00320000   |        1,322 |       510,292 |
| GLD      | GLD270129C00340000   |         1,074 |        548,814 | GLD270115P00315000   |        1,544 |       395,264 |
| GOOG     | GOOG270219C00305000  |           810 |        569,430 | GOOG270108P00275000  |        1,023 |       406,131 |
| GOOG     | GOOG270108C00285000  |         2,149 |        537,250 | GOOG270115P00270000  |          863 |       388,350 |
| GOOG     | GOOG270115C00280000  |           745 |        495,425 | GOOG270205P00275000  |          214 |       286,760 |
| GOOGL    | GOOGL270219C00315000 |        70,234 |     39,682,210 | GOOGL270108P00275000 |        6,214 |     1,690,208 |
| GOOGL    | GOOGL270115C00300000 |        65,569 |     10,950,023 | GOOGL270108P00272500 |        7,399 |     1,598,184 |
| GOOGL    | GOOGL270219C00300000 |         2,291 |      2,231,434 | GOOGL270108P00280000 |        1,889 |       904,831 |
| IBIT     | IBIT270219C00031000  |        15,539 |      1,693,751 | IBIT270108P00027000  |       48,249 |     2,894,940 |
| IBIT     | IBIT270219C00032000  |        18,517 |      1,610,979 | IBIT270115P00027000  |        4,320 |       388,800 |
| IBIT     | IBIT270219C00030000  |        10,789 |      1,542,827 | IBIT270108P00026000  |        9,949 |       328,317 |
| INTC     | INTC270115C00059000  |        17,792 |      2,811,136 | INTC270115P00055000  |        4,554 |     1,193,148 |
| INTC     | INTC270108C00058000  |        12,137 |      1,322,933 | INTC270219P00047500  |        2,897 |       695,280 |
| INTC     | INTC270108C00060000  |        16,351 |      1,013,762 | INTC270108P00052000  |        7,393 |       569,261 |
| IONQ     | IONQ270108C00033000  |         4,271 |        597,940 | IONQ270108P00031500  |        2,897 |       330,258 |
| IONQ     | IONQ270219C00035000  |         1,751 |        577,830 | IONQ270219P00030000  |          557 |       155,403 |
| IREN     | IREN270108C00013000  |        11,311 |        678,660 | IREN270115P00012000  |       10,208 |       796,224 |
| IREN     | IREN270115C00013000  |         5,259 |        504,864 | IREN270108P00012500  |        4,250 |       284,750 |
| IREN     | IREN270115C00014000  |         7,860 |        495,180 | IREN270205P00012000  |        1,687 |       239,554 |
| MARA     | MARA270108C00004500  |        43,918 |      1,010,114 | MARA270122P00003500  |        9,004 |        99,044 |
| MARA     | MARA270108C00005000  |        44,872 |        358,976 | MARA270115P00004000  |        3,712 |        70,528 |
| MRVL     | MRVL270108C00160000  |         4,043 |      1,536,340 | MRVL270219P00150000  |          327 |       399,594 |
| MRVL     | MRVL270108C00165000  |         4,251 |      1,084,005 | MRVL270115P00150000  |          556 |       334,156 |
| MRVL     | MRVL270115C00170000  |         2,907 |        930,240 | MRVL270115P00155000  |          363 |       295,482 |
| MSTR     | MSTR270108C00070000  |        40,543 |      5,392,219 | MSTR270108P00064000  |       12,582 |     4,240,134 |
| MSTR     | MSTR270108C00066000  |        15,315 |      3,905,325 | MSTR270108P00061000  |        8,915 |     1,854,320 |
| MSTR     | MSTR270108C00069000  |        20,897 |      3,343,520 | MSTR270115P00060000  |        3,475 |     1,014,700 |
| NET      | NET270115C00450000   |         1,526 |        894,236 | NET270108P00395000   |          654 |       467,610 |
| NET      | NET270219C00430000   |           165 |        560,505 | NET270108P00390000   |          631 |       355,884 |
| NET      | NET270108C00430000   |           656 |        393,600 | NET270115P00392500   |          274 |       307,702 |
| NFLX     | NFLX270108C00063000  |         6,498 |        617,310 | NFLX270122P00060000  |        1,939 |       455,665 |
| NFLX     | NFLX270122C00065000  |         1,808 |        442,960 | NFLX270219P00052500  |        3,678 |       367,800 |
| NFLX     | NFLX270219C00070000  |         1,890 |        325,080 | NFLX270219P00057500  |        1,518 |       323,334 |
| NVDA     | NVDA270219C00150000  |        17,089 |      7,860,940 | NVDA270104P00134000  |       22,431 |     2,848,737 |
| NVDA     | NVDA270108C00139000  |        26,441 |      6,292,958 | NVDA270108P00134000  |        4,765 |     1,739,225 |
| NVDA     | NVDA270104C00135000  |        31,543 |      5,078,423 | NVDA270108P00130000  |        7,579 |     1,591,590 |
| QCOM     | QCOM270108C00162500  |         2,365 |        541,585 | QCOM270115P00155000  |          222 |       119,880 |
| QCOM     | QCOM270108C00167500  |         2,555 |        344,925 | QCOM270108P00157500  |          287 |       111,069 |
| QQQ      | QQQ270104C00663000   |        25,608 |      8,476,248 | QQQ270219P00655000   |        9,023 |    14,734,559 |
| QQQ      | QQQ270104C00665000   |        31,284 |      7,508,160 | QQQ270104P00660000   |       48,397 |    13,260,778 |
| QQQ      | QQQ270115C00665000   |         6,931 |      7,034,965 | QQQ270129P00650000   |       12,357 |    12,740,067 |
| SLV      | SLV270219C00040000   |         3,225 |        622,425 | SLV270115P00038000   |          720 |        97,920 |
| SLV      | SLV270115C00040000   |         6,379 |        491,183 | SLV270108P00038000   |          920 |        91,080 |
| SMCI     | SMCI270108C00026500  |        30,385 |      2,035,795 | SMCI270219P00020000  |        2,551 |       232,141 |
| SMCI     | SMCI270108C00028500  |        30,175 |        603,500 | SMCI270108P00025500  |          817 |        78,432 |
| SMH      | SMH270219C00435000   |         1,103 |      2,924,053 | SMH270219P00400000   |        3,493 |     5,379,220 |
| SMH      | SMH270115C00450000   |         1,134 |        793,800 | SMH270219P00430000   |        1,185 |     3,152,100 |
| SMH      | SMH270108C00440000   |         1,086 |        725,448 | SMH270115P00400000   |        3,956 |     1,938,440 |
| SNDK     | SNDK270219C00090000  |         8,874 |      8,013,222 | SNDK270219P00075000  |        1,609 |     1,124,691 |
| SNDK     | SNDK270219C00092500  |         5,100 |      4,131,000 | SNDK270108P00080000  |        2,369 |       559,084 |
| SNDK     | SNDK270219C00095000  |         1,456 |      1,077,440 | SNDK270115P00083500  |          912 |       510,720 |
| SPCX     | SPCX270104C00152500  |        23,692 |      4,454,096 | SPCX270115P00150000  |        3,897 |     1,675,710 |
| SPCX     | SPCX270115C00155000  |         8,895 |      3,798,165 | SPCX270104P00150000  |       13,021 |     1,302,100 |
| SPCX     | SPCX261231C00152500  |       142,416 |      2,421,072 | SPCX270219P00150000  |        1,087 |     1,087,000 |
| SPY      | SPY270115C00725000   |        12,687 |      9,819,738 | SPY261231P00723000   |      469,927 |    23,496,350 |
| SPY      | SPY270104C00724000   |        34,547 |      7,773,075 | SPY270115P00720000   |       24,716 |    16,881,028 |
| SPY      | SPY270104C00725000   |        42,074 |      7,615,394 | SPY270104P00720000   |       74,418 |    13,469,658 |
| TLT      | TLT270122C00079500   |        30,567 |      1,039,278 | TLT270219P00075000   |      163,881 |     6,719,121 |
| TLT      | TLT270108C00078000   |        16,684 |        817,516 | TLT270219P00073000   |      163,153 |     2,936,754 |
| TLT      | TLT270219C00079000   |         8,170 |        767,980 | TLT270108P00077500   |       23,552 |       871,424 |
| TSLA     | TSLA270108C00390000  |        12,551 |     12,676,510 | TSLA270104P00385000  |       11,058 |     4,434,258 |
| TSLA     | TSLA261231C00390000  |       277,133 |      9,699,655 | TSLA270129P00385000  |        1,949 |     3,781,060 |
| TSLA     | TSLA270104C00390000  |        15,924 |      9,554,400 | TSLA270104P00387500  |        6,738 |     3,321,834 |
| TSM      | TSM270108C00347500   |         2,730 |      1,228,500 | TSM270219P00330000   |          576 |       924,480 |
| TSM      | TSM270115C00350000   |           823 |        662,515 | TSM270115P00305000   |        2,427 |       652,863 |
| TSM      | TSM270108C00345000   |         1,274 |        649,740 | TSM270219P00320000   |          389 |       478,470 |
| UNH      | UNH270115C00375000   |           777 |        252,525 | UNH270219P00350000   |           99 |       187,110 |
| WULF     | WULF270115C00011000  |        17,723 |        549,413 | WULF270115P00009500  |          700 |        51,100 |
| XLF      | XLF270205C00055500   |         1,489 |        151,878 | XLF270115P00054000   |        9,673 |       396,593 |
| XLU      | XLU270115C00043000   |           650 |         23,400 | XLU270219P00041000   |       10,050 |       391,950 |
| ^VIX     | VIX270217C00035000   |       114,771 |      7,804,428 | VIX270120P00017000   |       80,359 |     2,169,693 |
| ^VIX     | VIX270120C00019500   |        58,455 |      7,482,240 | VIX270120P00016000   |       89,758 |       807,822 |
| ^VIX     | VIX270120C00018500   |        23,492 |      3,758,720 | VIX270120P00017500   |        7,551 |       354,897 |

*premium = volume × lastPrice × 100 · OTM = calls strike>spot, puts strike<spot · T4 uses the cleaned chain: ≥2 DTE, OTM only, leveraged ETFs folded into their underlying, ^VIX ratio inverted · Net Signed Premium = bought calls/sold puts minus sold calls/bought puts, side from lastPrice vs bid/ask (prints outside the closing quote are not signed) · generated by options-flow-pipeline*

---

**Data quality:** requested: 56 · fetched: 56 · failed: 0 · gated: 10 · coverage: 68% quoted · 89% OI · stale volume: 16,890 contracts (34% of premium) dropped · run: scheduled 17:23 ET 12-31 · started 17:53 ET 12-31 (+30m)

_Signal check (full history, 2026-06-18 to 2026-12-23, single stocks): IC = average nightly rank correlation between a score and the following move. The interval is a block bootstrap over the overlapping windows; "separate windows" counts non-overlapping ones, the real sample size. A score whose IC flips sign between rising and falling baskets (both sides ±0.03 or more) is tracking market exposure. Describes the past; not a price forecast._

| Score                     | Horizon     | IC    | 95% interval   | Separate windows   | Rising baskets   | Falling baskets   | Sign flips            |
|:--------------------------|:------------|:------|:---------------|:-------------------|:-----------------|:------------------|:----------------------|
| Composite (strength rank) | 5 sessions  | -0.02 | -0.10 to +0.05 | 25                 | -0.05            | -0.01             | no                    |
| Trend                     | 5 sessions  | +0.00 | -0.09 to +0.10 | 25                 | -0.02            | +0.02             | no                    |
| Flow                      | 5 sessions  | -0.01 | -0.07 to +0.04 | 25                 | -0.06            | +0.02             | no                    |
| Rank v2 (shadow)          | 5 sessions  | +0.06 | -0.00 to +0.13 | 23                 | +0.07            | +0.06             | no                    |
| Composite (strength rank) | 10 sessions | +0.00 | -0.07 to +0.09 | 12                 | +0.02            | -0.01             | no                    |
| Trend                     | 10 sessions | +0.02 | -0.10 to +0.15 | 12                 | +0.08            | -0.02             | no                    |
| Flow                      | 10 sessions | +0.02 | -0.06 to +0.09 | 12                 | -0.05            | +0.05             | yes (market exposure) |
| Rank v2 (shadow)          | 10 sessions | +0.07 | -0.02 to +0.16 | 11                 | +0.14            | +0.03             | no                    |

_Rank v2 was designed on this same history, so its row above is in-sample. Out of sample (sessions after 2026-12-22, 5-session IC): 1 resolved so far, IC +0.11; the promotion rule needs 30+ with a positive average._