# Options Flow Report (v1.3) — 2026-12-29

**Run stats:** 56/56 tickers fetched · 0 failed · 46,352 contracts

> Changes (12-28): stretched up split into quiet and busy rally.

## Market Regime

**neutral risk · contango (VIX/VIX3M=0.84, DoD +0.00) · positive gamma (moves dampened) · elevated vol · choppy/rangebound — momentum de-emphasised**

`Vol: ELEVATED · Trend: CHOP · Risk: NEUTRAL · Gamma: POSITIVE · SPY GEX: $6,243M`

_Risk inputs (ratio vs its 20-day average): XLY/XLP above, HYG/LQD above, SMH/SPY below, IWM/SPY below, SPY/TLT above (3 of 5 above; 4+ = risk-on, 1 or fewer = risk-off; the headline label changes after 2 nights in a row)._

_1-day moves: SPY -0.3% · QQQ -0.6%._

_Pipeline knobs: mom×0.60 · conviction≥0.80_

_Expected range next session: SPY ±0.6% · QQQ ±0.9% (0.8 × ATM IV × √(1/252); size, not direction)._

## Strength rank (all tickers by composite)

_Describes current trend and flow. It has not predicted returns so far._

_ΔRank vs 2026-12-28 (last clean session; bad or degraded nights are never a baseline)._

| Rank (of 50)   | Ticker   | Composite   | Trend%   | Mom%   | Flow%   | Rot%   | Conviction   | ΔRank   | Exp. 5d move   |
|:---------------|:---------|:------------|:---------|:-------|:--------|:-------|:-------------|:--------|:---------------|
| 1              | AAPL     | 82.5        | 97       | 82     | 74      | 93     | NEUTRAL      | +7      | ±3%            |
| 2              | CRWD     | 76.5        | 91       | 78     | 68      | 90     | NEUTRAL      | +25     | ±6%            |
| 3              | TSLA     | 74.5        | 62       | 53     | 82      | 69     | NEUTRAL      | +1      | ±5%            |
| 4              | AMZN     | 74.3        | 89       | 72     | 65      | 96     | NEUTRAL      | +10     | ±3%            |
| 5              | AVGO     | 71.9        | 92       | 75     | 60      | 95     | NEUTRAL      | -2      | ±5%            |
| 6              | SPCX     | 71.4        | 73       | 67     | 70      | N/A    | NEUTRAL      | -4      | ±5%            |
| 7              | AI       | 68.3        | 19       | 26     | 98      | 14     | CONFLICT     | -1      | —              |
| 8              | TLT      | 68.0        | 59       | 50     | 73      | 61     | NEUTRAL      | +28     | ±1%            |
| 9              | QBTS     | 65.9        | 16       | 11     | 96      | 19     | CONFLICT     | +16     | —              |
| 10             | SNDK     | 64.7        | 53       | 53     | 72      | 50     | NEUTRAL      | +2      | ±9%            |
| 11             | MSTR     | 64.1        | 23       | 38     | 88      | 14     | CONFLICT     | +7      | ±10%           |
| 12             | EOSE     | 63.5        | 12       | 13     | 94      | 11     | CONFLICT     | -3      | —              |
| 13             | SMR      | 63.1        | 2        | 4      | 100     | 2      | CONFLICT     | +33     | —              |
| 14             | RGTI     | 62.1        | 25       | 28     | 84      | 28     | CONFLICT     | +2      | —              |
| 15             | NET      | 62.0        | 100      | 99     | 39      | 99     | NEUTRAL      | -8      | ±6%            |
| 16             | INTC     | 61.4        | 41       | 51     | 74      | 37     | NEUTRAL      | +1      | ±8%            |
| 17             | CIFR     | 61.1        | 9        | 14     | 92      | 8      | CONFLICT     | +4      | —              |
| 18             | IONQ     | 60.1        | 33       | 35     | 76      | 38     | NEUTRAL      | +15     | —              |
| 19             | RIOT     | 58.3        | 64       | 59     | 55      | 65     | NEUTRAL      | -14     | —              |
| 20             | SMCI     | 55.0        | 42       | 50     | 63      | 39     | NEUTRAL      | +22     | ±8%            |
| 21             | CLSK     | 54.4        | 8        | 14     | 82      | 8      | CONFLICT     | +29     | —              |
| 22             | MRVL     | 54.4        | 66       | 58     | 48      | 68     | NEUTRAL      | -11     | ±7%            |
| 23             | RKLB     | 52.5        | 27       | 27     | 68      | 38     | CONFLICT     | +5      | ±8%            |
| 24             | SPY      | 50.4        | 83       | 75     | 31      | 77     | CONFLICT     | -5      | ±1%            |
| 25             | QQQ      | 49.9        | 72       | 65     | 37      | 64     | NEUTRAL      | +10     | ±2%            |
| 26             | MARA     | 49.7        | 14       | 18     | 71      | 10     | CONFLICT     | -16     | —              |
| 27             | GOOG     | 49.3        | 39       | 39     | 56      | 47     | NEUTRAL      | -1      | ±4%            |
| 28             | NVDA     | 46.9        | 36       | 46     | 53      | 32     | NEUTRAL      | -5      | ±5%            |
| 29             | WULF     | 46.1        | 28       | 36     | 57      | 33     | NEUTRAL      | -16     | —              |
| 30             | QCOM     | 45.9        | 58       | 55     | 39      | 56     | NEUTRAL      | +2      | ±5%            |
| 31             | ARM      | 44.7        | 55       | 58     | 39      | 46     | NEUTRAL      | +10     | ±8%            |
| 32             | UNH      | 44.1        | 75       | 66     | 26      | 73     | CONFLICT     | +6      | ±4%            |
| 33             | GLD      | 42.5        | 47       | 48     | 40      | 44     | NEUTRAL      | +1      | ±3%            |
| 34             | IREN     | 40.0        | 5        | 15     | 61      | 3      | NEUTRAL      | -10     | ±12%           |
| 35             | CRWV     | 35.4        | 30       | 39     | 39      | 30     | NEUTRAL      | -4      | ±9%            |
| 36             | GOOGL    | 33.5        | 44       | 41     | 27      | 49     | NEUTRAL      | +4      | ±4%            |
| 37             | TSM      | 33.1        | 52       | 55     | 22      | 48     | NEUTRAL      | -15     | ±5%            |
| 38             | XLU      | 32.9        | 81       | 69     | 4       | 83     | CONFLICT     | -37     | —              |
| 39             | XLF      | 32.8        | 80       | 68     | 5       | 83     | CONFLICT     | -9      | ±2%            |
| 40             | IBIT     | 32.3        | 31       | 44     | 33      | 26     | NEUTRAL      | +5      | ±6%            |
| 41             | BABA     | 31.4        | 38       | 48     | 28      | 37     | NEUTRAL      | +3      | ±5%            |
| 42             | NFLX     | 31.3        | 48       | 51     | 21      | 44     | NEUTRAL      | -22     | ±6%            |
| 43             | HIMS     | 29.3        | 11       | 10     | 40      | 13     | NEUTRAL      | +4      | —              |
| 44             | SMH      | 28.3        | 50       | 53     | 15      | 48     | NEUTRAL      | -5      | ±5%            |
| 45             | SLV      | 26.6        | 20       | 21     | 30      | 26     | NEUTRAL      | -16     | ±5%            |
| 46             | HIVE     | 23.6        | 17       | 19     | 27      | 21     | NEUTRAL      | +3      | —              |
| 47             | OKLO     | 22.9        | 6        | 9      | 33      | 12     | NEUTRAL      | +1      | —              |
| 48             | ETHA     | 22.4        | 34       | 47     | 15      | 26     | NEUTRAL      | -11     | ±7%            |
| 49             | COIN     | 20.3        | 22       | 30     | 19      | 19     | NEUTRAL      | -6      | ±8%            |
| 50             | OPEN     | 17.1        | 3        | 3      | 25      | 6      | NEUTRAL      | -35     | —              |
| —              | XLE      | 68.2†       | 98       | 91     | N/A     | 88     | NEUTRAL      | ·       | —              |
| —              | XLV      | 67.0†       | 95       | 84     | N/A     | 90     | NEUTRAL      | ·       | —              |
| —              | XLP      | 66.4†       | 94       | 83     | N/A     | 90     | NEUTRAL      | ·       | —              |
| —              | XLRE     | 64.1†       | 88       | 74     | N/A     | 89     | NEUTRAL      | ·       | —              |
| —              | XLB      | 63.5†       | 86       | 84     | N/A     | 76     | NEUTRAL      | ·       | —              |
| —              | XLC      | 62.9†       | 84       | 73     | N/A     | 82     | NEUTRAL      | ·       | —              |
| —              | BIL      | 60.5†       | 78       | 80     | N/A     | 71     | NEUTRAL      | ·       | —              |
| —              | XLY      | 60.0†       | 77       | 65     | N/A     | 85     | NEUTRAL      | ·       | —              |
| —              | XLK      | 57.6†       | 70       | 67     | N/A     | 61     | NEUTRAL      | ·       | —              |
| —              | XLI      | 57.0†       | 69       | 59     | N/A     | 69     | NEUTRAL      | ·       | —              |
| —              | HYG      | 56.4†       | 67       | 62     | N/A     | 65     | NEUTRAL      | ·       | —              |
| —              | IWM      | 54.1†       | 61       | 57     | N/A     | 62     | NEUTRAL      | ·       | —              |
| —              | LQD      | 52.3†       | 56       | 47     | N/A     | 63     | NEUTRAL      | ·       | —              |
| —              | CPER     | 48.2†       | 45       | 46     | N/A     | 44     | NEUTRAL      | ·       | —              |
| —              | AAPX     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ANT      | N/A         | N/A      | N/A    | 20      | N/A    | INSUFFICIENT | ·       | ±8%            |
| —              | NVDU     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | NVDX     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | TSLL     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^GSPC    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^SKEW    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^VIX     | N/A         | N/A      | N/A    | 9       | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^VIX3M   | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^VVIX    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |

_† no flow reading; flow counted as neutral in the composite, so the name is not ranked (—) and never a rank mover._

_Exp. 5d move: the typical size of a 5-session move priced by the options (0.8 × ATM IV × √(5/252)); size, not direction._

_Expected-move check (2026-12-24): actual 5-session moves averaged 0.87 of the one-sd implied move over the last 60 resolved sessions (fair 0.80; warn outside 0.65–0.95)._

## Sector Rotation / Relative Strength (top 15)

| Ticker   |   RS Rating |   Rel Str 63d | RS New-High   | Dual-Mom   |
|:---------|------------:|--------------:|:--------------|:-----------|
| CRWD     |          99 |           3.5 | No            | above cash |
| NET      |          97 |          16.2 | No            | above cash |
| AAPL     |          96 |           7.7 | No            | above cash |
| AMZN     |          94 |          14.4 | No            | above cash |
| AVGO     |          93 |          15.6 | No            | above cash |
| XLE      |          91 |           6.6 | No            | above cash |
| XLV      |          90 |          10.2 | No            | above cash |
| XLP      |          88 |          13.5 | No            | above cash |
| XLRE     |          86 |          12.9 | No            | above cash |
| MRVL     |          85 |         -36   | No            | above cash |
| XLF      |          83 |           7.4 | No            | below cash |
| XLY      |          82 |          12.1 | No            | below cash |
| XLC      |          80 |           7.8 | No            | below cash |
| UNH      |          78 |          -1.7 | No            | above cash |
| XLU      |          77 |          14   | No            | above cash |

## Option Skew — Extremes (top/bottom 8)

_Board-wide: protection demand in its usual range across the board (typical name z -0.9 vs its own norm; of the 29 names with a fit tonight and 10+ prior sessions; 3 fitted with shorter history left out: 0 at z +1 or more, 13 at −1 or less). Hedging arrows are measured net of this move._

| Ticker   | Group    | Tilt             | Skew25 (vol pts)   | 90-110   | ATM IV %   | Skew/IV   | 1d Skew25   | 1d Skew/IV   | Hedging                       | z    | Flow        | Positioning   |
|:---------|:---------|:-----------------|:-------------------|:---------|:-----------|:----------|:------------|:-------------|:------------------------------|:-----|:------------|:--------------|
| SPY      | top 8    | put-skewed       | 4.3                | N/A      | 12.5       | 0.34      | +0.2        | +0.01        | steady → ~ (vol-level effect) | +0.6 | Neutral -9  |               |
| QQQ      | top 8    | put-skewed       | 5.4                | 11.8     | 18.5       | 0.29      | +0.4        | +0.01        | hedging building ↑            | +1.0 | Neutral +4  |               |
| XLF      | top 8    | put-skewed       | 3.3                | N/A      | 14.9       | 0.22      | -0.8        | -0.06        | n/a (short history)           |      | Neutral -2  |               |
| SMH      | top 8    | put-skewed       | 5.8                | 6.7      | 41.6       | 0.14      | -1.1        | -0.03        | steady →                      | +0.5 | Neutral -5  |               |
| AAPL     | top 8    | put-skewed       | 3.2                | 7.6      | 22.9       | 0.14      | +0.1        | 0.00         | steady →                      | -0.5 | Neutral -4  |               |
| IBIT     | top 8    | put-skewed       | 7.4                | 7.5      | 55.9       | 0.13      | -0.3        | 0.00         | steady →                      | -0.2 | Neutral -10 |               |
| AMZN     | top 8    | put-skewed       | 3.5                | 6.2      | 27.7       | 0.13      | +0.4        | +0.02        | steady →                      | +0.5 | Neutral -2  |               |
| CRWV     | top 8    | put-skewed       | 6.8                | 6.1      | 80.3       | 0.08      | +2.7        | +0.04        | steady →                      | +0.4 | Neutral -2  |               |
| TLT      | bottom 8 | call-skewed      | -1.0               | N/A      | 10.8       | -0.09     | -0.5        | -0.05        | hedging easing ↓              | -1.1 | Bull +34    | speculative   |
| RKLB     | bottom 8 | least put-skewed | 0.5                | 0.8      | 69.3       | 0.01      | -1.1        | -0.02        | steady →                      | -0.5 | Neutral -6  |               |
| SLV      | bottom 8 | least put-skewed | 0.5                | 1.1      | 44.6       | 0.01      | +0.7        | +0.02        | steady →                      | +0.1 | Neutral +19 |               |
| SNDK     | bottom 8 | put-skewed       | 1.8                | 2.0      | 84.0       | 0.02      | +1.7        | +0.02        | steady → ~ (vol-level effect) | 0.0  | Neutral +1  |               |
| GOOGL    | bottom 8 | put-skewed       | 1.0                | 3.0      | 31.9       | 0.03      | -1.5        | -0.05        | steady →                      | -0.6 | Neutral +0  |               |
| INTC     | bottom 8 | put-skewed       | 2.3                | 1.7      | 73.1       | 0.03      | +2.6        | +0.04        | steady →                      | +0.1 | Bear -34    |               |
| QCOM     | bottom 8 | put-skewed       | 1.5                | 1.5      | 44.4       | 0.03      | +1.4        | +0.03        | steady →                      | -0.2 | Neutral +7  |               |
| NET      | bottom 8 | put-skewed       | 1.9                | 2.3      | 55.2       | 0.03      | +0.4        | +0.01        | steady →                      | 0.0  | Neutral -1  |               |

_32 of 56 tickers had a fittable smile. Skew25 = how much more an out-of-the-money put costs than the matching out-of-the-money call, in vol points, at a constant 30-day tenor, re-derived from bid/ask mids (Yahoo's own IV field is not used). Positive = puts richer, the normal state — so read the *ranking*, not the level. Tilt is by sign: call-skewed = Skew/IV below 0; least put-skewed = 0 to 0.02; put-skewed above. Hedging = tonight's Skew/IV against the name's own previous 20 sessions (z = standard deviations from that average), net of the typical name's move tonight (the Board-wide line above): building when z is at least +1, easing at −1 or below, else steady (building also needs the 1d Skew25 change above zero); n/a until 10 prior sessions exist. It describes protection demand, not a price forecast. 1d = change since the name's previous session. A Hedging arrow marked ~ (vol-level effect) means Skew/IV and Skew25 moved in opposite directions: the ratio moved because ATM IV moved, not because put premium did._

## Mega-Cap Tech Skew

| Ticker   | Skew25 (vol pts)   | 90-110   | ATM IV %   | Skew/IV   | Rank     | Read                | Hedging              | z    | Flow        | Positioning   |
|:---------|:-------------------|:---------|:-----------|:----------|:---------|:--------------------|:---------------------|:-----|:------------|:--------------|
| NVDA     | 3.1                | 3.8      | 47.2       | 0.07      | 15 of 32 | put-skewed          | steady →             | +0.2 | Neutral +0  |               |
| AAPL     | 3.2                | 7.6      | 22.9       | 0.14      | 5 of 32  | steep put skew      | steady →             | -0.5 | Neutral -4  |               |
| AMZN     | 3.5                | 6.2      | 27.7       | 0.13      | 7 of 32  | steep put skew      | steady →             | +0.5 | Neutral -2  |               |
| GOOGL    | 1.0                | 3.0      | 31.9       | 0.03      | 28 of 32 | put-skewed          | steady →             | -0.6 | Neutral +0  |               |
| TSLA     | 3.1                | 4.1      | 45.0       | 0.07      | 14 of 32 | put-skewed          | steady →             | -0.6 | Neutral -3  |               |
| AVGO     | N/A                | 5.9      | 40.1       | N/A       | N/A      | put-skewed (90-110) | n/a (no fit tonight) |      | Neutral -10 |               |

_Mega-cap tech: 5 of 6 fitted · median Skew/IV 0.07 vs 0.05 for the other names · downside protection in line with the rest of the board · steepest: AAPL, AMZN · flattest: GOOGL._ _Steep put skew = put-skewed and in the top quarter of the board (rank 8 or better of 32)._

_Flow = premium-weighted flow score: 100 × (bought calls + sold puts − sold calls − bought puts) ÷ total out-of-the-money premium, sides estimated from the last trade against bid/ask (a last trade outside the closing quote is left unsigned); Bull at +20 or more, Bear at −20 or less. Positioning: defensive = hedging building with Bear flow; speculative = hedging easing with Bull flow; blank otherwise. Positioning describes what is being hedged and flowed tonight. It is not a price forecast._

## Stretch & Reversal Watch (experimental)

| Watch                      | Tonight                                                                                                                                                                     | Flagged   | Backtest (before live)                                          | Live since 2026-11-06                                                             | Vs similar-vol names           |
|:---------------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:----------|:----------------------------------------------------------------|:----------------------------------------------------------------------------------|:-------------------------------|
| hedging unwinding          | none                                                                                                                                                                        | 0 of 29   | 205 flags · +1.7% vs avg name · 60% beat it                     | 26 flags, 11 distinct · +2.4% vs avg name · 64% beat it                           | +1.3% before live · -1.3% live |
| quiet rally (experimental) | EOSE (+31%, z 1.4, turnover 0.4×, not crowded, fade not yet active, 1d -1.7%), MSTR (+8%, z 0.5, sector-rel +1%, turnover 0.7×, not crowded, fade not yet active, 1d -1.6%) | 2 of 33   | in-sample: 182 distinct · -1.1% vs similar-vol (-2.3% to +0.0%) | none resolved yet (counts from 2026-12-28)                                        | test: 0 of 40 live flags       |
| busy rally (experimental)  | none                                                                                                                                                                        | 0 of 33   | in-sample: 87 distinct · +0.5% vs similar-vol (-1.3% to +2.3%)  | none resolved yet (counts from 2026-12-28)                                        | no test set                    |
| washed out                 | none                                                                                                                                                                        | 0 of 29   | 118 flags · -0.1% vs avg name · 57% beat it (no edge so far)    | 61 flags, 34 distinct · +3.1% vs avg name · 53% beat it                           | +0.2% before live · +2.4% live |
| puts closing               | SMR (100% puts), GOOG (100% puts), INTC (100% puts), QBTS (99% puts), WULF (98% puts)                                                                                       | 9 of 46   | 858 flags · +0.7% vs avg name · 56% beat it (to 2026-11-16)     | 134 flags, 46 distinct · +0.3% vs avg name · 57% beat it (counts from 2026-11-16) | +0.4% before live · -1.4% live |

_Records as of 2026-12-21 (the latest flag night whose 5-session outcome is known; a flag resolves 5 clean sessions later, bad snapshots skipped). Backtest records are frozen (records/prelive_frozen.json). Live: a name flagged again within 5 sessions counts once (distinct); the stats are over the distinct flags. Vs similar-vol names: the same distinct flags against the average of names within 20 percentile points of the same 20-session volatility; the weak tag is judged on these._

_Quiet / busy rally left out tonight: 1 stretched-up ETF (too few similar-volatility peers to score) and 0 single stocks with no turnover reading._

_Experimental, not proven. Hedging unwinding = tonight's Skew/IV at z -1.5 or lower against the name's own norm, net of the board (as the Hedging column): protection being sold off. Quiet rally / busy rally = a single stock up 5% or more over the last 5 sessions, with options turnover below / at or above 1.2× (both experimental; their in-sample record is every distinct flag before the live start, against names of similar volatility, with a night-resampled 95% interval; quiet rally is removed from the email if its first 40 live flags average zero or more, or if the interval of its first 160 is not wholly below zero); z = that move over its 20-session realised vol, sector-rel = against its sector ETF, turnover = 5-session options premium over its 60-session average, crowded = at least 2 of: least put-skewed, hedging easing (z −1 or lower), Bull flow; fade active = the first down night with a 10+ rank drop while z is 1.5 or more. Washed out = down 5% or more with hedging at z +2 or more on its own norm. Puts closing = the fifth of names where puts made up most of the out-of-the-money positions closed in the previous session (volume matched against the drop in open interest): protection taken off. The record columns score each past flag 5 sessions later against the average name that night (prices from the option chains' implied forwards). The backtest is in-sample: the thresholds were picked on that same history, so it flatters the flags; the live column counts only flags raised since this block was added and is the one that matters. If the live record does not hold up, the block goes. Not a price forecast._

## Research detectors (not promoted)

- BOUNCE SETUP: unwind after stress (fired 12-17; stress peak 12-10)
- Call-skewed breadth 0% of 29 names (60-session pct 15%), speculative 0% · TLT call-skewed 1 night (INVERTED, INFORMED-LIKE); IONQ (INFORMED-LIKE); IREN (INFORMED-LIKE); NFLX (INFORMED-LIKE); RKLB (INFORMED-LIKE); TSM (INFORMED-LIKE) · entering inverted: TLT · leaving inverted: BABA, HIMS, INTC, IREN
- TOP TRIGGER: first turn (ts_rising, breadth_dropping)

_Research only: these detectors are scored in reports/research/summary.md and reach the email only once their record passes the promotion rule (n ≥ 30 distinct events, CI clear of 0, same sign as before live). Setup readings are early by design; the trigger is the timing signal. Describes positioning, not a price forecast._

## Rank v2 (shadow, unproven)

_Shadow rank under test (docs/ranking-v2.md): trend with the volatility tilt removed, smoothed over ~3 sessions; flow has no weight (Flow% shown only). Stocks and ETFs are ranked separately. It replaces nothing until it passes the promotion rule fixed in advance. Describes positioning; not a price forecast._

**Single stocks**

| v2 (of 36)   | Ticker   | Strength rank   | Trend%   | Vol 20d   | Flow% (not used)   |
|:-------------|:---------|:----------------|:---------|:----------|:-------------------|
| 1            | NET      | 15              | 100      | 5.2%      | 39                 |
| 2            | SNDK     | 10              | 53       | 6.6%      | 72                 |
| 3            | MRVL     | 22              | 66       | 5.0%      | 48                 |
| 4            | RIOT     | 19              | 64       | 6.3%      | 55                 |
| 5            | AVGO     | 5               | 92       | 4.0%      | 60                 |
| 6            | CRWD     | 2               | 91       | 3.7%      | 68                 |
| 7            | TSLA     | 3               | 62       | 4.6%      | 82                 |
| 8            | ARM      | 31              | 55       | 5.5%      | 39                 |
| 9            | AAPL     | 1               | 97       | 1.4%      | 74                 |
| 10           | AMZN     | 4               | 89       | 2.0%      | 65                 |
| 11           | UNH      | 32              | 75       | 1.4%      | 26                 |
| 12           | TSM      | 37              | 52       | 3.1%      | 22                 |
| 13           | IONQ     | 18              | 33       | 8.1%      | 76                 |
| 14           | QCOM     | 30              | 58       | 3.6%      | 39                 |
| 15           | RGTI     | 14              | 25       | 8.8%      | 84                 |
| 16           | WULF     | 29              | 28       | 8.3%      | 57                 |
| 17           | CRWV     | 35              | 30       | 8.0%      | 39                 |
| 18           | NVDA     | 28              | 36       | 4.3%      | 53                 |
| 19           | SMCI     | 20              | 42       | 4.9%      | 63                 |
| 20           | RKLB     | 23              | 27       | 5.4%      | 68                 |
| 21           | INTC     | 16              | 41       | 4.5%      | 74                 |
| 22           | QBTS     | 9               | 16       | 8.5%      | 96                 |
| 23           | GOOGL    | 36              | 44       | 2.3%      | 27                 |
| 24           | MARA     | 26              | 14       | 8.0%      | 71                 |
| 25           | EOSE     | 12              | 12       | 10.2%     | 94                 |
| 26           | MSTR     | 11              | 23       | 6.5%      | 88                 |
| 27           | CIFR     | 17              | 9        | 8.3%      | 92                 |
| 28           | GOOG     | 27              | 39       | 2.3%      | 56                 |
| 29           | NFLX     | 42              | 48       | 2.0%      | 21                 |
| 30           | CLSK     | 21              | 8        | 8.8%      | 82                 |
| 31           | BABA     | 41              | 38       | 1.9%      | 28                 |
| 32           | IREN     | 34              | 5        | 7.9%      | 61                 |
| 33           | COIN     | 49              | 22       | 5.2%      | 19                 |
| 34           | OKLO     | 47              | 6        | 5.8%      | 33                 |
| 35           | SMR      | 13              | 2        | 6.3%      | 100                |
| 36           | HIMS     | 43              | 11       | 3.1%      | 40                 |

**ETFs (ranked among ETFs only)**

| v2 (of 9)   | Ticker   | Strength rank   | Trend%   | Vol 20d   | Flow% (not used)   |
|:------------|:---------|:----------------|:---------|:----------|:-------------------|
| 1           | SPY      | 24              | 83       | 1.3%      | 31                 |
| 2           | QQQ      | 25              | 72       | 1.8%      | 37                 |
| 3           | SMH      | 44              | 50       | 3.5%      | 15                 |
| 4           | XLF      | 39              | 80       | 1.1%      | 5                  |
| 5           | ETHA     | 48              | 34       | 3.8%      | 15                 |
| 6           | IBIT     | 40              | 31       | 4.5%      | 33                 |
| 7           | TLT      | 8               | 59       | 0.7%      | 73                 |
| 8           | GLD      | 33              | 47       | 1.5%      | 40                 |
| 9           | SLV      | 45              | 20       | 3.0%      | 30                 |


---

# Flow Detail

## T4 — OTM Flow Summary (ranked by OTM Call/Put premium ratio)

|   Rank | Ticker   |   Premium Ratio |   Premium Ratio All |   Total Call Premium |   Total Put Premium |   Net Signed Premium |   Close Price | 1-Day Return   | 1-Week Return   | % Close to MA20   | % Close to MA50   | % Close to High   | % Close to Low   |   52 Week High |   52 Week Low |   MA20 | MA50   |
|-------:|:---------|----------------:|--------------------:|---------------------:|--------------------:|---------------------:|--------------:|:---------------|:----------------|:------------------|:------------------|:------------------|:-----------------|---------------:|--------------:|-------:|:-------|
|      1 | MSTR     |            5.25 |               10.31 |           22,277,113 |           4,240,585 |              334,824 |         62.61 | -1.56%         | 7.99%           | -2.87%            | -35.20%           | -68.22%           | 21.22%           |         197    |         51.65 |  64.46 | 96.62  |
|      2 | TLT      |            3.59 |                0.1  |            4,862,285 |           1,355,898 |            2,131,623 |         79.45 | -0.28%         | -0.66%          | -1.38%            | -1.73%            | -12.56%           | 3.95%            |          90.86 |         76.43 |  80.56 | 80.84  |
|      3 | TSLA     |            2.91 |                0.6  |           47,788,877 |          16,432,153 |           -1,738,907 |        384.24 | -0.41%         | -1.86%          | 0.24%             | 0.06%             | -17.03%           | 29.21%           |         463.12 |        297.38 | 383.32 | 384.03 |
|      4 | INTC     |            2.89 |                0.08 |           16,871,064 |           5,839,673 |           -7,655,078 |         57.5  | -1.61%         | -2.87%          | 0.67%             | -9.45%            | -59.61%           | 56.17%           |         142.35 |         36.82 |  57.12 | 63.50  |
|      5 | IONQ     |            2.85 |                2.45 |            4,601,425 |           1,614,203 |              -91,119 |         32.05 | 8.39%          | -11.54%         | 2.32%             | 7.50%             | -56.48%           | 58.04%           |          73.65 |         20.28 |  31.32 | 29.81  |
|      6 | SNDK     |            2.79 |                0.08 |           21,345,992 |           7,637,553 |              208,092 |         86.52 | -1.35%         | -5.80%          | -4.34%            | -21.43%           | -70.60%           | 194.24%          |         294.3  |         29.41 |  90.45 | 110.11 |
|      7 | RKLB     |            2.78 |                0.2  |            2,498,009 |             897,336 |             -202,145 |         53.67 | -0.99%         | -12.19%         | -5.72%            | -2.90%            | -64.46%           | 27.42%           |         151    |         42.12 |  56.92 | 55.27  |
|      8 | CRWD     |            2.73 |                3.92 |           10,446,370 |           3,820,166 |              297,843 |        263.13 | 1.48%          | 2.74%           | 5.99%             | 9.64%             | -8.31%            | 207.11%          |         286.99 |         85.68 | 248.27 | 239.99 |
|      9 | AAPL     |            2.71 |                2.53 |           28,779,103 |          10,632,109 |           -1,512,774 |        343.4  | -0.10%         | 0.41%           | 0.37%             | -0.67%            | -4.83%            | 41.07%           |         360.83 |        243.42 | 342.15 | 345.72 |
|     10 | IREN     |            2.47 |                0.34 |            3,486,266 |           1,411,911 |             -834,502 |         14.12 | 1.07%          | 4.59%           | 3.48%             | -20.45%           | -80.03%           | 27.55%           |          70.71 |         11.07 |  13.64 | 17.75  |
|     10 | SPCX     |            2.47 |                1.89 |           47,594,664 |          19,291,450 |          -12,917,580 |        154.5  | 0.02%          | 1.80%           | 6.39%             | 8.90%             | -31.53%           | 47.38%           |         225.64 |        104.83 | 145.22 | 141.87 |
|     12 | AMZN     |            2.21 |                4.29 |           16,558,673 |           7,480,746 |             -600,745 |        273.99 | -0.02%         | 1.62%           | 4.80%             | 5.97%             | -4.60%            | 39.79%           |         287.2  |        196    | 261.45 | 258.56 |
|     13 | AVGO     |            1.84 |                1.45 |           21,553,953 |          11,714,727 |           -3,340,295 |        397.98 | -1.52%         | -0.45%          | 10.81%            | 16.81%            | -19.60%           | 43.16%           |         495    |        278    | 359.16 | 340.69 |
|     14 | GOOG     |            1.74 |                0.03 |           10,183,483 |           5,864,787 |              177,850 |        281.75 | -1.40%         | -1.44%          | 0.94%             | -1.93%            | -30.34%           | 10.13%           |         404.47 |        255.82 | 279.11 | 287.29 |
|     15 | MRVL     |            1.71 |                0.02 |            4,774,368 |           2,785,271 |             -204,883 |        159.62 | -1.41%         | -8.74%          | 1.24%             | -5.45%            | -51.61%           | 125.80%          |         329.88 |         70.69 | 157.66 | 168.82 |
|     16 | NVDA     |            1.56 |                0.05 |           49,244,683 |          31,562,518 |              214,643 |        140.11 | -1.23%         | -0.94%          | 2.63%             | -14.68%           | -42.43%           | 18.49%           |         243.37 |        118.25 | 136.53 | 164.22 |
|     17 | NET      |            1.46 |                1.68 |            2,986,930 |           2,040,894 |              -26,645 |        397.54 | 0.94%          | -0.12%          | 9.47%             | 22.97%            | -1.42%            | 150.29%          |         403.26 |        158.83 | 363.15 | 323.28 |
|     18 | IBIT     |            1.33 |                1.82 |            3,603,209 |           2,711,506 |             -619,887 |         27.11 | -1.49%         | 7.28%           | -1.45%            | -23.81%           | -51.24%           | 12.86%           |          55.6  |         24.02 |  27.51 | 35.58  |
|     19 | CRWV     |            1.29 |                0.12 |            7,642,128 |           5,919,099 |             -320,471 |         56.46 | -2.30%         | 2.92%           | 13.30%            | 10.53%            | -59.16%           | 50.96%           |         138.25 |         37.4  |  49.83 | 51.08  |
|     20 | GLD      |            1.2  |                0.02 |            8,477,085 |           7,035,143 |            1,745,167 |        324.24 | -1.45%         | -2.13%          | -3.77%            | -7.21%            | -36.39%           | 3.27%            |         509.7  |        313.96 | 336.96 | 349.44 |
|     21 | UNH      |            1.19 |                0.66 |            3,535,915 |           2,979,810 |              493,893 |        353.85 | -0.38%         | 1.47%           | 0.90%             | -5.50%            | -23.35%           | 38.24%           |         461.62 |        255.97 | 350.7  | 374.43 |
|     22 | BABA     |            1.07 |                0.09 |            1,839,654 |           1,717,155 |             -147,065 |         81.68 | -1.90%         | -3.59%          | -4.24%            | -11.45%           | -54.90%           | 0.89%            |         181.1  |         80.96 |  85.3  | 92.24  |
|     23 | QQQ      |            1    |                0.12 |          103,505,111 |         103,377,368 |            8,453,067 |        674.72 | -0.58%         | -0.48%          | 2.35%             | 0.53%             | -11.55%           | 21.44%           |         762.86 |        555.6  | 659.24 | 671.15 |
|     24 | TSM      |            0.94 |                0.13 |            4,893,109 |           5,196,316 |             -250,745 |        342.59 | -1.56%         | -4.32%          | -1.25%            | -8.18%            | -29.72%           | 14.41%           |         487.47 |        299.45 | 346.92 | 373.12 |
|     25 | COIN     |            0.87 |                0.02 |            2,477,154 |           2,839,116 |             -166,623 |         96.4  | -1.71%         | -0.44%          | -1.41%            | -20.25%           | -63.36%           | 13.81%           |         263.07 |         84.7  |  97.78 | 120.88 |
|     26 | SPY      |            0.81 |                0.57 |           97,678,850 |         120,851,143 |          -20,357,843 |        736.27 | -0.31%         | 0.65%           | 1.82%             | -0.15%            | -5.80%            | 17.00%           |         781.62 |        629.28 | 723.13 | 737.41 |
|     26 | NFLX     |            0.81 |               78.98 |            3,397,430 |           4,201,496 |            1,250,426 |         63.03 | -2.43%         | -0.06%          | 3.07%             | 1.53%             | -42.15%           | 11.44%           |         108.95 |         56.56 |  61.15 | 62.08  |
|     28 | GOOGL    |            0.8  |                0.1  |           18,946,423 |          23,610,912 |             -129,321 |        285.55 | -1.59%         | -1.59%          | 0.90%             | -1.65%            | -30.12%           | 10.25%           |         408.61 |        259    | 283    | 290.34 |
|     29 | SMH      |            0.7  |                0.01 |            8,132,535 |          11,631,694 |           -1,028,535 |        444.03 | -1.74%         | -4.70%          | 0.27%             | -6.11%            | -33.91%           | 23.39%           |         671.83 |        359.86 | 442.83 | 472.94 |
|     30 | ANT      |            0.55 |                0.36 |           55,716,172 |         100,617,479 |           -4,973,733 |        150.34 | -2.48%         | 1.24%           | 14.08%            | N/A               | -7.12%            | 103.57%          |         161.87 |         73.85 | 131.78 | N/A    |
|     31 | ETHA     |            0.38 |                0.21 |              315,497 |             836,840 |              -15,328 |         34.65 | -1.39%         | 4.30%           | 1.68%             | -17.25%           | -55.15%           | 17.58%           |          77.25 |         29.47 |  34.08 | 41.87  |
|     32 | ^VIX     |            0    |                0.86 |           14,080,601 |              18,378 |                    0 |         15.55 | 0.78%          | -8.53%          | -22.34%           | -26.70%           | -61.15%           | 12.68%           |          40.03 |         13.8  |  20.02 | 21.21  |

## T2 — Premium Ratio Leaderboard (all strikes, call subtotal ≥ $1,000,000)

|   Rank | Ticker   |   Premium Ratio |   Call Volume |   Call Premium |   Put Volume |   Put Premium |
|-------:|:---------|----------------:|--------------:|---------------:|-------------:|--------------:|
|      1 | NFLX     |           78.98 |       125,075 |    275,459,832 |        9,843 |     3,487,517 |
|      2 | MSTR     |           10.31 |        42,998 |     17,001,420 |        5,713 |     1,648,416 |
|      3 | AMZN     |            4.29 |        18,897 |     32,499,044 |       17,272 |     7,580,317 |
|      4 | CRWD     |            3.92 |         8,527 |      4,148,441 |        2,060 |     1,059,540 |
|      5 | AAPL     |            2.53 |        83,947 |     21,771,787 |       37,900 |     8,607,026 |
|      6 | IONQ     |            2.45 |        18,074 |      2,979,980 |        8,559 |     1,215,326 |
|      7 | SPCX     |            1.89 |        16,319 |     53,591,356 |      143,587 |    28,415,087 |
|      8 | IBIT     |            1.82 |        18,081 |      2,107,807 |        6,886 |     1,157,374 |
|      9 | NET      |            1.68 |         1,256 |      1,061,318 |          409 |       632,321 |
|     10 | AVGO     |            1.45 |         5,658 |     24,344,922 |        8,360 |    16,846,614 |
|     11 | ^VIX     |            0.86 |        88,879 |      6,470,975 |       39,112 |     7,485,705 |
|     12 | UNH      |            0.66 |         1,744 |      1,730,905 |        1,234 |     2,633,363 |
|     13 | TSLA     |            0.6  |       168,694 |     23,187,137 |       69,625 |    38,355,012 |
|     14 | SPY      |            0.57 |       663,477 |    110,492,945 |    1,352,778 |   194,467,694 |
|     15 | ANT      |            0.36 |        64,496 |     23,124,890 |      118,289 |    63,433,322 |
|     16 | IREN     |            0.34 |        22,388 |      2,195,255 |        8,932 |     6,396,904 |
|     17 | QCOM     |            0.23 |         1,884 |      1,018,526 |          740 |     4,352,146 |
|     18 | TSM      |            0.13 |         6,669 |     10,099,505 |        6,738 |    76,118,669 |
|     19 | QQQ      |            0.12 |       305,331 |     34,441,666 |    1,043,621 |   293,203,561 |
|     19 | CRWV     |            0.12 |         9,123 |      6,878,522 |       11,731 |    57,576,841 |
|     21 | GOOGL    |            0.1  |         8,643 |     13,308,513 |       18,606 |   137,763,024 |
|     21 | TLT      |            0.1  |        71,922 |      3,244,054 |       37,115 |    32,144,500 |
|     23 | BABA     |            0.09 |         6,452 |      1,948,684 |        3,779 |    22,063,620 |
|     24 | INTC     |            0.08 |        38,170 |     10,947,925 |       31,418 |   140,079,740 |
|     24 | SNDK     |            0.08 |        14,335 |     12,182,465 |       15,953 |   154,543,310 |
|     26 | NVDA     |            0.05 |       275,989 |     24,805,292 |       84,133 |   523,289,988 |
|     27 | GOOG     |            0.03 |        12,677 |      3,276,597 |        7,663 |   112,568,857 |
|     28 | COIN     |            0.02 |         1,223 |      1,480,200 |        9,232 |    89,629,897 |
|     28 | MRVL     |            0.02 |         2,542 |      1,756,072 |        7,088 |    72,047,268 |
|     28 | GLD      |            0.02 |         3,915 |      3,224,620 |       15,922 |   142,086,816 |
|     31 | SMH      |            0.01 |         2,267 |      4,370,220 |       31,466 |   434,939,092 |
|     31 | SLV      |            0.01 |         1,897 |      1,111,322 |       26,074 |    80,901,660 |

## T1 — Top 4 Premiums per Ticker (rows ≥ $250,000)

| Ticker   | Call Contract        |   Call Volume |   Call Premium | Put Contract         |   Put Volume |   Put Premium |
|:---------|:---------------------|--------------:|---------------:|:---------------------|-------------:|--------------:|
| AAPL     | AAPL270219C00360000  |        19,989 |     13,452,597 | AAPL261230P00342500  |       33,479 |     3,280,942 |
| AAPL     | AAPL261230C00345000  |        46,412 |      3,156,016 | AAPL261230P00425000  |          234 |     1,907,802 |
| AAPL     | AAPL261230C00342500  |        15,472 |      2,908,736 | AAPL261230P00430000  |          202 |     1,752,552 |
| AAPL     | AAPL270219C00350000  |         2,074 |      2,254,438 | AAPL270115P00340000  |        3,985 |     1,665,730 |
| AMZN     | AMZN270115C00250000  |         4,882 |     12,327,050 | AMZN270219P00325000  |          515 |     2,650,190 |
| AMZN     | AMZN261231C00250000  |         4,774 |     11,328,702 | AMZN270115P00325000  |          454 |     2,306,320 |
| AMZN     | AMZN270115C00275000  |         7,514 |      4,681,222 | AMZN270115P00310000  |          454 |     1,625,320 |
| AMZN     | AMZN270219C00260000  |         1,727 |      4,162,070 | AMZN261230P00272500  |       15,849 |       998,487 |
| ANT      | ANT270115C00150000   |         7,687 |      7,148,910 | ANT261231P00155000   |       30,551 |    18,238,947 |
| ANT      | ANT261231C00155000   |        40,959 |      5,939,055 | ANT270122P00145000   |       20,734 |    16,172,520 |
| ANT      | ANT270122C00072000   |           643 |      5,018,615 | ANT261231P00150000   |       54,059 |    15,947,405 |
| ANT      | ANT261231C00150000   |        15,207 |      5,018,310 | ANT261231P00160000   |       12,945 |    13,074,450 |
| ARM      | ARM270115C00190000   |           257 |        160,625 | ARM270115P00360000   |        2,490 |    44,361,840 |
| ARM      | ARM270219C00190000   |            81 |        128,304 | ARM270115P00420000   |        1,050 |    25,064,550 |
| ARM      | ARM270115C00210000   |           634 |        126,166 | ARM270115P00280000   |          382 |     3,741,690 |
| ARM      | ARM270115C00180000   |            72 |         73,800 | ARM270115P00260000   |          300 |     2,374,500 |
| AVGO     | AVGO261231C00320000  |         1,001 |      8,528,520 | AVGO270115P00500000  |        1,304 |    13,372,520 |
| AVGO     | AVGO270115C00320000  |         1,011 |      8,067,780 | AVGO261230P00402500  |        2,192 |     1,260,400 |
| AVGO     | AVGO261231C00385000  |         3,468 |      4,921,092 | AVGO261230P00400000  |        2,947 |     1,167,012 |
| AVGO     | AVGO270115C00240000  |           178 |      2,827,530 | AVGO261231P00400000  |        1,917 |     1,046,682 |
| BABA     | BABA270219C00070000  |           615 |        821,025 | BABA270115P00150000  |        1,290 |     8,622,360 |
| BABA     | BABA270219C00080000  |           752 |        488,800 | BABA270115P00125000  |        1,572 |     6,681,000 |
| BABA     | BABA270115C00085000  |         2,409 |        392,667 | BABA270115P00145000  |          545 |     3,466,200 |
| BABA     | BABA270108C00085000  |         2,676 |        246,192 | BABA270115P00170000  |          372 |     3,294,060 |
| COIN     | COIN270115C00005000  |            87 |        795,615 | COIN270115P00250000  |        3,254 |    50,599,700 |
| COIN     | COIN270115C00100000  |           563 |        247,720 | COIN270115P00160000  |        3,360 |    21,201,600 |
| COIN     | COIN270219C00100000  |           254 |        237,490 | COIN270115P00145000  |        1,853 |     8,985,197 |
| COIN     | COIN270219C00110000  |           319 |        199,375 | COIN270115P00210000  |          765 |     8,843,400 |
| CRWD     | CRWD270115C00077500  |            77 |      1,439,746 | CRWD270219P00270000  |          166 |       411,680 |
| CRWD     | CRWD261231C00265000  |         2,993 |      1,017,620 | CRWD270115P00250000  |          350 |       234,500 |
| CRWD     | CRWD261231C00270000  |         5,032 |        880,600 | CRWD270219P00200000  |          799 |       207,740 |
| CRWD     | CRWD270219C00270000  |           425 |        810,475 | CRWD261231P00260000  |          745 |       205,620 |
| CRWV     | CRWV270115C00050000  |         2,704 |      2,157,792 | CRWV270115P00100000  |        6,103 |    26,645,698 |
| CRWV     | CRWV261231C00042000  |         1,234 |      1,925,040 | CRWV270115P00120000  |        2,370 |    14,878,860 |
| CRWV     | CRWV261231C00050000  |         2,791 |      1,814,150 | CRWV270115P00110000  |        2,517 |    13,677,378 |
| CRWV     | CRWV270219C00065000  |         2,394 |        981,540 | CRWV270115P00090000  |          741 |     2,374,905 |
| ETHA     | ETHA270108C00030000  |           222 |        108,780 | ETHA270108P00034000  |        3,413 |       402,734 |
| ETHA     | ETHA270122C00040000  |           640 |         36,480 | ETHA270108P00033000  |        3,664 |       296,784 |
| GLD      | GLD270115C00325000   |         1,443 |      1,031,745 | GLD270115P00425000   |        6,730 |    68,040,300 |
| GLD      | GLD270219C00340000   |         1,348 |        889,680 | GLD270115P00400000   |        4,782 |    36,166,266 |
| GLD      | GLD270219C00325000   |           575 |        737,725 | GLD261231P00400000   |        3,785 |    28,482,125 |
| GLD      | GLD270219C00330000   |           549 |        565,470 | GLD270115P00475000   |          625 |     9,398,125 |
| GOOG     | GOOG270129C00300000  |         2,724 |      1,130,460 | GOOG270115P00480000  |        4,663 |    91,809,807 |
| GOOG     | GOOG270115C00300000  |         4,340 |        781,200 | GOOG270115P00360000  |        1,131 |     8,691,735 |
| GOOG     | GOOG261231C00285000  |         4,917 |        693,297 | GOOG270115P00355000  |          955 |     6,871,225 |
| GOOG     | GOOG270219C00300000  |           696 |        671,640 | GOOG270115P00340000  |          914 |     5,196,090 |
| GOOGL    | GOOGL270115C00270000 |         2,486 |      4,524,520 | GOOGL270115P00360000 |        6,834 |    51,596,700 |
| GOOGL    | GOOGL261231C00270000 |         2,652 |      4,147,728 | GOOGL270115P00370000 |        4,509 |    37,582,515 |
| GOOGL    | GOOGL270115C00275000 |         1,851 |      2,767,245 | GOOGL270115P00350000 |        4,680 |    30,443,400 |
| GOOGL    | GOOGL270115C00280000 |         1,654 |      1,869,020 | GOOGL270115P00355000 |        2,583 |    18,140,409 |
| HIMS     | HIMS261231C00012000  |         1,463 |         99,484 | HIMS270219P00033000  |          150 |       309,000 |
| IBIT     | IBIT270219C00030000  |         7,942 |        945,098 | IBIT270219P00027000  |        2,334 |       494,808 |
| IBIT     | IBIT270122C00024000  |         1,351 |        495,817 | IBIT270219P00028000  |          977 |       261,836 |
| IBIT     | IBIT270122C00026000  |         1,771 |        400,246 | IBIT270115P00027000  |        1,640 |       203,360 |
| IBIT     | IBIT270115C00030000  |         7,017 |        266,646 | IBIT270219P00024000  |        1,935 |       197,370 |
| INTC     | INTC270219C00060000  |        13,316 |      6,591,420 | INTC270115P00100000  |       13,093 |    55,448,855 |
| INTC     | INTC270115C00060000  |         8,070 |      1,670,490 | INTC270115P00105000  |        6,820 |    32,736,000 |
| INTC     | INTC270129C00060000  |         3,875 |      1,588,750 | INTC270115P00110000  |        6,165 |    32,088,825 |
| INTC     | INTC261231C00058000  |        12,909 |      1,097,265 | INTC270115P00095000  |        5,340 |    19,806,060 |
| IONQ     | IONQ270115C00028000  |         2,042 |        929,110 | IONQ261231P00033000  |        2,609 |       380,914 |
| IONQ     | IONQ261231C00028000  |         2,032 |        741,680 | IONQ261231P00032000  |        4,123 |       379,316 |
| IONQ     | IONQ261231C00033000  |        12,003 |        660,165 | IONQ261231P00034000  |        1,007 |       229,596 |
| IONQ     | IONQ270115C00030000  |         1,997 |        649,025 | IONQ270219P00030000  |          820 |       225,500 |
| IREN     | IREN270115C00014000  |         5,238 |        701,892 | IREN270115P00050000  |        1,000 |     3,565,000 |
| IREN     | IREN270219C00015000  |         2,529 |        531,090 | IREN270115P00037000  |        1,043 |     2,419,760 |
| IREN     | IREN261231C00014000  |         9,937 |        526,661 | IREN261231P00015000  |        2,168 |       223,304 |
| IREN     | IREN270115C00015000  |         4,684 |        435,612 | IREN261231P00014000  |        4,721 |       188,840 |
| MARA     | MARA270115C00005000  |         4,613 |        138,390 | MARA270115P00005000  |        8,409 |       479,313 |
| MRVL     | MRVL270219C00165000  |           614 |        824,602 | MRVL270115P00280000  |        2,374 |    28,428,650 |
| MRVL     | MRVL270108C00160000  |           588 |        379,260 | MRVL270115P00260000  |        2,361 |    24,023,175 |
| MRVL     | MRVL261231C00160000  |         1,035 |        296,010 | MRVL270115P00250000  |        1,518 |    13,587,618 |
| MRVL     | MRVL270115C00160000  |           305 |        256,200 | MRVL270115P00230000  |          835 |     6,007,825 |
| MSTR     | MSTR270219C00065000  |        18,580 |     13,897,840 | MSTR261231P00080000  |          273 |       481,845 |
| MSTR     | MSTR270115C00070000  |         6,385 |      1,353,620 | MSTR261231P00063000  |        2,105 |       399,950 |
| MSTR     | MSTR261231C00065000  |        12,588 |        944,100 | MSTR270122P00065000  |          591 |       398,925 |
| MSTR     | MSTR261231C00063000  |         5,445 |        805,860 | MSTR261231P00062000  |        2,744 |       367,696 |
| NET      | NET261231C00400000   |           999 |        489,510 | NET270122P00420000   |           78 |       248,040 |
| NET      | NET270115C00380000   |           108 |        313,740 | NET270129P00380000   |          122 |       203,496 |
| NET      | NET270115C00400000   |           149 |        258,068 | NET270129P00355000   |          209 |       180,785 |
| NFLX     | NFLX270115C00041000  |        60,002 |    137,464,582 | NFLX270115P00080000  |          926 |     1,450,116 |
| NFLX     | NFLX270115C00040000  |        30,002 |     71,674,778 | NFLX261231P00064000  |        6,097 |       701,155 |
| NFLX     | NFLX270115C00042000  |        30,011 |     65,784,112 | NFLX270115P00081000  |          394 |       681,226 |
| NFLX     | NFLX270115C00065000  |         5,060 |        536,360 | NFLX270219P00060000  |        2,426 |       655,020 |
| NVDA     | NVDA261231C00140000  |        39,204 |      7,644,780 | NVDA270115P00200000  |       30,691 |   185,373,640 |
| NVDA     | NVDA261230C00140000  |        46,660 |      5,785,840 | NVDA270115P00210000  |       16,361 |   116,359,432 |
| NVDA     | NVDA261230C00142000  |       119,854 |      5,752,992 | NVDA270115P00195000  |       20,195 |   111,274,450 |
| NVDA     | NVDA261230C00141000  |        70,271 |      5,621,680 | NVDA270115P00205000  |       16,886 |   110,282,466 |
| OKLO     | OKLO270115C00021000  |         1,748 |        197,524 | OKLO270115P00075000  |          130 |       701,610 |
| OKLO     | OKLO261231C00020000  |         1,048 |         61,832 | OKLO270115P00045000  |          120 |       287,400 |
| QCOM     | QCOM270115C00160000  |           838 |        653,640 | QCOM270115P00210000  |          404 |     1,956,976 |
| QCOM     | QCOM270115C00165000  |           358 |        192,246 | QCOM270115P00240000  |          134 |     1,047,880 |
| QCOM     | QCOM270115C00175000  |           440 |         93,280 | QCOM270115P00220000  |          146 |       853,370 |
| QCOM     | QCOM270115C00170000  |           248 |         79,360 | QCOM270115P00250000  |           56 |       493,920 |
| QQQ      | QQQ261230C00675000   |        50,949 |     10,189,800 | QQQ261229P00677000   |      382,237 |   103,586,227 |
| QQQ      | QQQ261229C00670000   |        22,122 |      9,755,802 | QQQ261229P00678000   |      255,578 |    96,864,062 |
| QQQ      | QQQ261229C00674000   |       226,636 |      7,252,352 | QQQ261229P00676000   |      329,884 |    57,069,932 |
| QQQ      | QQQ270129C00680000   |         5,624 |      7,243,712 | QQQ261229P00679000   |       75,922 |    35,683,340 |
| RKLB     | RKLB270219C00070000  |         2,924 |        438,600 | RKLB270115P00165000  |          331 |     3,639,676 |
| RKLB     | RKLB270219C00055000  |           724 |        387,340 | RKLB270115P00090000  |          257 |       904,640 |
| RKLB     | RKLB270115C00060000  |         1,195 |        137,425 | RKLB270108P00056000  |          904 |       346,232 |
| SLV      | SLV270219C00025000   |           326 |        424,452 | SLV270115P00095000   |        6,014 |    34,670,710 |
| SLV      | SLV270219C00030000   |           401 |        302,354 | SLV270115P00055000   |       15,011 |    26,494,415 |
| SLV      | SLV261230C00025000   |           198 |        245,520 | SLV270115P00070000   |        3,459 |    11,293,635 |
| SLV      | SLV270219C00040000   |           972 |        138,996 | SLV270115P00090000   |        1,590 |     8,442,900 |
| SMH      | SMH270219C00460000   |           717 |      1,568,796 | SMH270115P00580000   |       17,001 |   235,293,840 |
| SMH      | SMH270219C00450000   |           442 |      1,170,416 | SMH270115P00595000   |        7,169 |   107,291,254 |
| SMH      | SMH270115C00460000   |         1,078 |        955,108 | SMH270115P00550000   |        4,642 |    50,314,638 |
| SMH      | SMH270219C00220000   |            30 |        675,900 | SMH270115P00600000   |        2,654 |    42,039,360 |
| SNDK     | SNDK270219C00100000  |         6,494 |      4,383,450 | SNDK270115P00206250  |        4,500 |    54,630,000 |
| SNDK     | SNDK270205C00090000  |         4,175 |      3,590,500 | SNDK270115P00168750  |        6,620 |    53,986,100 |
| SNDK     | SNDK270115C00075000  |         1,571 |      2,136,560 | SNDK270115P00175000  |        3,723 |    33,395,310 |
| SNDK     | SNDK270115C00080000  |         2,095 |      2,071,955 | SNDK270115P00200000  |        1,110 |    12,531,900 |
| SPCX     | SPCX270115C00120000  |         4,585 |     16,070,425 | SPCX261230P00157500  |       29,985 |    10,044,975 |
| SPCX     | SPCX261231C00120000  |         4,507 |     15,756,472 | SPCX261230P00155000  |       50,025 |     7,703,850 |
| SPCX     | SPCX261231C00125000  |         3,634 |     10,974,680 | SPCX261231P00152500  |       54,927 |     5,822,262 |
| SPCX     | SPCX270115C00125000  |         3,593 |     10,789,779 | SPCX261230P00160000  |        8,650 |     4,844,000 |
| SPY      | SPY261229C00735000   |       454,913 |     46,401,126 | SPY261229P00737000   |      785,771 |    77,005,558 |
| SPY      | SPY270108C00700000   |         6,521 |     24,681,985 | SPY261229P00738000   |      360,975 |    69,668,175 |
| SPY      | SPY261229C00734000   |       109,917 |     22,642,902 | SPY261229P00739000   |      100,459 |    29,635,405 |
| SPY      | SPY261230C00736000   |        92,126 |     16,766,932 | SPY261230P00736000   |      105,573 |    18,158,556 |
| TLT      | TLT270219C00081000   |        19,428 |      1,534,812 | TLT270115P00090000   |       15,000 |    15,825,000 |
| TLT      | TLT270115C00080000   |        15,347 |        844,085 | TLT270115P00087000   |        9,755 |     7,413,800 |
| TLT      | TLT270219C00082000   |        10,870 |        576,110 | TLT270115P00095000   |        3,020 |     4,684,020 |
| TLT      | TLT270115C00082000   |        26,277 |        289,047 | TLT270115P00084000   |        9,340 |     4,221,680 |
| TSLA     | TSLA261230C00390000  |       100,685 |      7,148,635 | TSLA261230P00385000  |       40,289 |    12,489,590 |
| TSLA     | TSLA261230C00385000  |        31,687 |      7,129,575 | TSLA261230P00387500  |       24,332 |    11,460,372 |
| TSLA     | TSLA261230C00387500  |        36,213 |      4,780,116 | TSLA270115P00450000  |        1,325 |     8,702,600 |
| TSLA     | TSLA270115C00005000  |           109 |      4,128,811 | TSLA270115P00390000  |        3,679 |     5,702,450 |
| TSM      | TSM270115C00330000   |         2,057 |      4,288,845 | TSM270115P00450000   |        2,803 |    29,560,438 |
| TSM      | TSM261231C00330000   |         2,009 |      2,748,312 | TSM270115P00460000   |        2,274 |    26,546,676 |
| TSM      | TSM270115C00340000   |         1,059 |      1,546,140 | TSM270115P00500000   |          830 |    12,902,350 |
| TSM      | TSM270115C00350000   |         1,544 |      1,516,208 | TSM270115P00430000   |          831 |     7,109,205 |
| UNH      | UNH270219C00350000   |           359 |        825,700 | UNH261231P00500000   |           60 |       879,120 |
| UNH      | UNH270115C00370000   |           673 |        434,085 | UNH270115P00355000   |          650 |       802,750 |
| UNH      | UNH270219C00360000   |           137 |        241,120 | UNH270219P00340000   |          397 |       482,355 |
| UNH      | UNH270122C00385000   |           575 |        230,000 | UNH270115P00390000   |          127 |       469,138 |
| XLF      | XLF270115C00055000   |         5,252 |        745,784 | XLF261231P00056500   |       21,473 |     1,245,434 |
| ^VIX     | VIX270217C00035000   |        61,458 |      3,503,106 | VIX270120P00019000   |       16,908 |     3,212,520 |
| ^VIX     | VIX270120C00020000   |        14,086 |      1,084,622 | VIX270120P00018000   |       14,639 |     1,742,041 |
| ^VIX     | VIX270120C00018000   |         7,787 |        973,375 | VIX270120P00022500   |        3,008 |     1,473,920 |
| ^VIX     | VIX270120C00017000   |         5,548 |        909,872 | VIX270217P00019500   |        4,557 |     1,057,224 |

## T3 — Top 3 OTM Premiums per Ticker (rows ≥ $250,000)

| Ticker   | Call Contract        |   Call Volume |   Call Premium | Put Contract         |   Put Volume |   Put Premium |
|:---------|:---------------------|--------------:|---------------:|:---------------------|-------------:|--------------:|
| AAPL     | AAPL270219C00360000  |        19,989 |     13,452,597 | AAPL261230P00342500  |       33,479 |     3,280,942 |
| AAPL     | AAPL261230C00345000  |        46,412 |      3,156,016 | AAPL270115P00340000  |        3,985 |     1,665,730 |
| AAPL     | AAPL270219C00350000  |         2,074 |      2,254,438 | AAPL261231P00342500  |        9,260 |     1,361,220 |
| AMZN     | AMZN270115C00275000  |         7,514 |      4,681,222 | AMZN261230P00272500  |       15,849 |       998,487 |
| AMZN     | AMZN261230C00275000  |        25,071 |      2,131,035 | AMZN270219P00270000  |          755 |       913,550 |
| AMZN     | AMZN261231C00275000  |         9,725 |      1,546,275 | AMZN270115P00270000  |        1,682 |       731,670 |
| ANT      | ANT261231C00155000   |        40,959 |      5,939,055 | ANT270122P00145000   |       20,734 |    16,172,520 |
| ANT      | ANT270219C00160000   |         4,188 |      4,941,840 | ANT261231P00150000   |       54,059 |    15,947,405 |
| ANT      | ANT270205C00165000   |         6,084 |      4,867,200 | ANT270108P00150000   |       14,259 |     9,111,501 |
| AVGO     | AVGO270219C00400000  |         1,009 |      2,526,536 | AVGO270219P00370000  |          835 |     1,044,585 |
| AVGO     | AVGO270115C00400000  |         1,123 |      1,470,007 | AVGO261230P00395000  |        4,607 |       815,439 |
| AVGO     | AVGO270219C00430000  |         1,097 |      1,421,712 | AVGO270122P00380000  |          801 |       664,830 |
| BABA     | BABA270115C00085000  |         2,409 |        392,667 | BABA270115P00080000  |        1,760 |       357,280 |
| COIN     | COIN270115C00100000  |           563 |        247,720 | COIN270115P00095000  |          686 |       356,720 |
| COIN     | COIN270219C00100000  |           254 |        237,490 | COIN261231P00095000  |        2,510 |       306,220 |
| CRWD     | CRWD261231C00265000  |         2,993 |      1,017,620 | CRWD270115P00250000  |          350 |       234,500 |
| CRWD     | CRWD261231C00270000  |         5,032 |        880,600 | CRWD270219P00200000  |          799 |       207,740 |
| CRWD     | CRWD270219C00270000  |           425 |        810,475 | CRWD261231P00260000  |          745 |       205,620 |
| CRWV     | CRWV270219C00065000  |         2,394 |        981,540 | CRWV270115P00050000  |        6,094 |       920,194 |
| CRWV     | CRWV270122C00060000  |         2,470 |        765,700 | CRWV270115P00045000  |       10,650 |       628,350 |
| CRWV     | CRWV270219C00070000  |         2,312 |        663,544 | CRWV270115P00055000  |        1,345 |       443,850 |
| ETHA     | ETHA270122C00040000  |           640 |         36,480 | ETHA270108P00034000  |        3,413 |       402,734 |
| ETHA     | ETHA270115C00037000  |           348 |         32,016 | ETHA270108P00033000  |        3,664 |       296,784 |
| GLD      | GLD270115C00325000   |         1,443 |      1,031,745 | GLD270115P00317000   |        2,094 |       818,754 |
| GLD      | GLD270219C00340000   |         1,348 |        889,680 | GLD270129P00312000   |        1,514 |       661,618 |
| GLD      | GLD270219C00325000   |           575 |        737,725 | GLD270115P00312000   |        2,031 |       517,905 |
| GOOG     | GOOG270129C00300000  |         2,724 |      1,130,460 | GOOG261231P00280000  |        5,537 |       935,753 |
| GOOG     | GOOG270115C00300000  |         4,340 |        781,200 | GOOG270219P00250000  |        1,488 |       700,848 |
| GOOG     | GOOG261231C00285000  |         4,917 |        693,297 | GOOG270219P00275000  |          348 |       435,000 |
| GOOGL    | GOOGL270115C00300000 |         6,948 |      1,806,480 | GOOGL270219P00285000 |        6,723 |    10,454,265 |
| GOOGL    | GOOGL270219C00305000 |         1,588 |      1,516,540 | GOOGL261230P00285000 |       20,655 |     3,098,250 |
| GOOGL    | GOOGL270219C00290000 |           931 |      1,460,739 | GOOGL261231P00285000 |        9,471 |     2,159,388 |
| IBIT     | IBIT270219C00030000  |         7,942 |        945,098 | IBIT270219P00027000  |        2,334 |       494,808 |
| IBIT     | IBIT270115C00030000  |         7,017 |        266,646 | IBIT270115P00027000  |        1,640 |       203,360 |
| INTC     | INTC270219C00060000  |        13,316 |      6,591,420 | INTC270219P00055000  |        1,393 |       640,780 |
| INTC     | INTC270115C00060000  |         8,070 |      1,670,490 | INTC270122P00055000  |        2,390 |       616,620 |
| INTC     | INTC270129C00060000  |         3,875 |      1,588,750 | INTC270219P00050000  |        2,189 |       569,140 |
| IONQ     | IONQ261231C00033000  |        12,003 |        660,165 | IONQ261231P00032000  |        4,123 |       379,316 |
| IONQ     | IONQ270219C00035000  |         1,342 |        382,470 | IONQ270219P00030000  |          820 |       225,500 |
| IONQ     | IONQ270108C00034000  |         3,604 |        345,984 | IONQ270108P00032000  |          839 |       138,435 |
| IREN     | IREN270219C00015000  |         2,529 |        531,090 | IREN261231P00014000  |        4,721 |       188,840 |
| IREN     | IREN270115C00015000  |         4,684 |        435,612 | IREN270115P00014000  |        1,308 |       158,268 |
| IREN     | IREN261231C00015000  |        18,809 |        319,753 | IREN261231P00013500  |        6,173 |       123,460 |
| MRVL     | MRVL270219C00165000  |           614 |        824,602 | MRVL270115P00155000  |        1,014 |       666,198 |
| MRVL     | MRVL270108C00160000  |           588 |        379,260 | MRVL270108P00155000  |          486 |       240,570 |
| MRVL     | MRVL261231C00160000  |         1,035 |        296,010 | MRVL270115P00152500  |          355 |       204,125 |
| MSTR     | MSTR270219C00065000  |        18,580 |     13,897,840 | MSTR261231P00062000  |        2,744 |       367,696 |
| MSTR     | MSTR270115C00070000  |         6,385 |      1,353,620 | MSTR261231P00062500  |        2,168 |       336,040 |
| MSTR     | MSTR261231C00065000  |        12,588 |        944,100 | MSTR261231P00061000  |        2,331 |       237,762 |
| NET      | NET261231C00400000   |           999 |        489,510 | NET270129P00380000   |          122 |       203,496 |
| NET      | NET270115C00400000   |           149 |        258,068 | NET270129P00355000   |          209 |       180,785 |
| NFLX     | NFLX270115C00065000  |         5,060 |        536,360 | NFLX270219P00060000  |        2,426 |       655,020 |
| NFLX     | NFLX270219C00065000  |         1,459 |        517,945 | NFLX261231P00063000  |        9,677 |       503,204 |
| NFLX     | NFLX270219C00070000  |         1,489 |        272,487 | NFLX270219P00057500  |        2,315 |       425,960 |
| NVDA     | NVDA261230C00142000  |       119,854 |      5,752,992 | NVDA261230P00140000  |       76,953 |     8,541,783 |
| NVDA     | NVDA261230C00141000  |        70,271 |      5,621,680 | NVDA261230P00139000  |       46,611 |     3,309,381 |
| NVDA     | NVDA270115C00141000  |         6,853 |      3,803,415 | NVDA261231P00140000  |       17,976 |     3,127,824 |
| QQQ      | QQQ261230C00675000   |        50,949 |     10,189,800 | QQQ261230P00674000   |       39,419 |     8,751,018 |
| QQQ      | QQQ270129C00680000   |         5,624 |      7,243,712 | QQQ270115P00670000   |        8,057 |     6,510,056 |
| QQQ      | QQQ270115C00680000   |         8,485 |      6,974,670 | QQQ270129P00665000   |        4,731 |     4,858,737 |
| RKLB     | RKLB270219C00070000  |         2,924 |        438,600 | RKLB270115P00050000  |          933 |       145,548 |
| RKLB     | RKLB270219C00055000  |           724 |        387,340 | RKLB270129P00050000  |          313 |        83,571 |
| SMH      | SMH270219C00460000   |           717 |      1,568,796 | SMH270219P00430000   |          810 |     1,683,990 |
| SMH      | SMH270219C00450000   |           442 |      1,170,416 | SMH270115P00440000   |          939 |     1,256,382 |
| SMH      | SMH270115C00460000   |         1,078 |        955,108 | SMH270115P00435000   |          715 |       865,150 |
| SNDK     | SNDK270219C00100000  |         6,494 |      4,383,450 | SNDK270219P00080000  |        1,178 |       918,840 |
| SNDK     | SNDK270205C00090000  |         4,175 |      3,590,500 | SNDK261231P00086500  |        2,786 |       554,414 |
| SNDK     | SNDK270219C00090000  |         1,542 |      1,579,008 | SNDK261231P00085000  |        3,772 |       490,360 |
| SPCX     | SPCX261230C00155000  |        66,018 |      6,931,890 | SPCX261231P00152500  |       54,927 |     5,822,262 |
| SPCX     | SPCX270122C00155000  |         6,998 |      4,338,760 | SPCX261230P00152500  |       45,502 |     2,366,104 |
| SPCX     | SPCX270115C00165000  |        22,243 |      3,870,282 | SPCX270219P00150000  |        2,306 |     1,990,078 |
| SPY      | SPY261230C00737000   |       103,329 |     13,536,099 | SPY261230P00736000   |      105,573 |    18,158,556 |
| SPY      | SPY261230C00738000   |        83,799 |      7,625,709 | SPY261230P00735000   |      101,336 |    13,579,024 |
| SPY      | SPY261231C00737000   |        30,415 |      6,934,620 | SPY261229P00736000   |    1,249,148 |     9,993,184 |
| TLT      | TLT270219C00081000   |        19,428 |      1,534,812 | TLT270205P00076500   |       20,504 |       471,592 |
| TLT      | TLT270115C00080000   |        15,347 |        844,085 | TLT270106P00079000   |        5,644 |       146,744 |
| TLT      | TLT270219C00082000   |        10,870 |        576,110 | TLT270219P00079000   |        1,226 |       128,730 |
| TSLA     | TSLA261230C00390000  |       100,685 |      7,148,635 | TSLA261230P00382500  |       24,060 |     4,667,640 |
| TSLA     | TSLA261230C00385000  |        31,687 |      7,129,575 | TSLA261230P00380000  |       32,061 |     3,654,954 |
| TSLA     | TSLA261230C00387500  |        36,213 |      4,780,116 | TSLA270115P00380000  |        1,733 |     1,854,310 |
| TSM      | TSM270115C00350000   |         1,544 |      1,516,208 | TSM270219P00340000   |          654 |     1,187,010 |
| TSM      | TSM270115C00380000   |         1,574 |        355,724 | TSM270115P00340000   |          427 |       462,014 |
| TSM      | TSM270115C00360000   |           429 |        268,125 | TSM270115P00342500   |          361 |       431,395 |
| UNH      | UNH270115C00370000   |           673 |        434,085 | UNH270219P00340000   |          397 |       482,355 |
| UNH      | UNH270219C00360000   |           137 |        241,120 | UNH270115P00345000   |          533 |       408,811 |
| UNH      | UNH270122C00385000   |           575 |        230,000 | UNH270219P00350000   |          241 |       390,661 |
| ^VIX     | VIX270217C00035000   |        61,458 |      3,503,106 | VIXW270106P00015000  |        3,654 |        10,962 |
| ^VIX     | VIX270120C00020000   |        14,086 |      1,084,622 | VIX270217P00015000   |          237 |         2,844 |
| ^VIX     | VIX270120C00018000   |         7,787 |        973,375 | VIX270120P00015000   |          458 |         2,290 |

*premium = volume × lastPrice × 100 · OTM = calls strike>spot, puts strike<spot · T4 uses the cleaned chain: ≥2 DTE, OTM only, leveraged ETFs folded into their underlying, ^VIX ratio inverted · Net Signed Premium = bought calls/sold puts minus sold calls/bought puts, side from lastPrice vs bid/ask (prints outside the closing quote are not signed) · generated by options-flow-pipeline*

---

**Data quality:** requested: 56 · fetched: 56 · failed: 0 · gated: 10 · coverage: 71% quoted · 89% OI · stale volume: 17,801 contracts (31% of premium) dropped · run: scheduled 17:23 ET 12-29 · started 17:53 ET 12-29 (+30m)

_Signal check (full history, 2026-06-18 to 2026-12-21, single stocks): IC = average nightly rank correlation between a score and the following move. The interval is a block bootstrap over the overlapping windows; "separate windows" counts non-overlapping ones, the real sample size. A score whose IC flips sign between rising and falling baskets (both sides ±0.03 or more) is tracking market exposure. Describes the past; not a price forecast._

| Score                     | Horizon     | IC    | 95% interval   | Separate windows   | Rising baskets   | Falling baskets   | Sign flips            |
|:--------------------------|:------------|:------|:---------------|:-------------------|:-----------------|:------------------|:----------------------|
| Composite (strength rank) | 5 sessions  | -0.03 | -0.10 to +0.05 | 24                 | -0.05            | -0.01             | no                    |
| Trend                     | 5 sessions  | +0.00 | -0.10 to +0.10 | 24                 | -0.02            | +0.01             | no                    |
| Flow                      | 5 sessions  | -0.01 | -0.06 to +0.04 | 24                 | -0.06            | +0.02             | no                    |
| Rank v2 (shadow)          | 5 sessions  | +0.06 | -0.00 to +0.13 | 23                 | +0.07            | +0.06             | no                    |
| Composite (strength rank) | 10 sessions | +0.00 | -0.08 to +0.09 | 11                 | +0.02            | -0.01             | no                    |
| Trend                     | 10 sessions | +0.01 | -0.11 to +0.15 | 11                 | +0.08            | -0.02             | no                    |
| Flow                      | 10 sessions | +0.02 | -0.06 to +0.09 | 11                 | -0.04            | +0.05             | yes (market exposure) |
| Rank v2 (shadow)          | 10 sessions | +0.07 | -0.02 to +0.16 | 11                 | +0.14            | +0.03             | no                    |

_Rank v2 was designed on this same history, so its row above is in-sample. Out of sample (sessions after 2026-12-22, 5-session IC): none resolved yet; the promotion rule needs 30+ with a positive average._