# Options Flow Report (v1.3) — 2026-12-30

**Run stats:** 56/56 tickers fetched · 0 failed · 45,585 contracts

> Changes (12-28): stretched up split into quiet and busy rally.

## Market Regime

**neutral risk · contango (VIX/VIX3M=0.88, DoD +0.04) · negative gamma (moves amplified) · elevated vol · choppy/rangebound — momentum tilted**

`Vol: ELEVATED · Trend: CHOP · Risk: NEUTRAL · Gamma: NEGATIVE · SPY GEX: $-2,905M`

_Risk inputs (ratio vs its 20-day average): XLY/XLP above, HYG/LQD above, SMH/SPY below, IWM/SPY below, SPY/TLT above (3 of 5 above; 4+ = risk-on, 1 or fewer = risk-off; the headline label changes after 2 nights in a row)._

_1-day moves: SPY -0.9% · QQQ -0.8%._

_Pipeline knobs: mom×0.85 · conviction≥0.80_

_Expected range next session: SPY ±0.7% · QQQ ±1.0% (0.8 × ATM IV × √(1/252); size, not direction)._

## Strength rank (all tickers by composite)

_Describes current trend and flow. It has not predicted returns so far._

_ΔRank vs 2026-12-29 (last clean session; bad or degraded nights are never a baseline)._

| Rank (of 50)   | Ticker   | Composite   | Trend%   | Mom%   | Flow%   | Rot%   | Conviction   | ΔRank   | Exp. 5d move   |
|:---------------|:---------|:------------|:---------|:-------|:--------|:-------|:-------------|:--------|:---------------|
| 1              | CRWD     | 79.4        | 98       | 83     | 63      | 99     | NEUTRAL      | +1      | ±6%            |
| 2              | RIOT     | 75.0        | 69       | 63     | 80      | 64     | NEUTRAL      | +17     | —              |
| 3              | AMZN     | 71.8        | 89       | 74     | 57      | 94     | NEUTRAL      | +1      | ±3%            |
| 4              | NET      | 69.5        | 100      | 100    | 44      | 100    | NEUTRAL      | +11     | ±7%            |
| 5              | UNH      | 68.3        | 75       | 59     | 63      | 74     | NEUTRAL      | +27     | ±5%            |
| 6              | AAPL     | 67.7        | 92       | 79     | 47      | 90     | NEUTRAL      | -5      | ±3%            |
| 7              | GOOGL    | 66.3        | 42       | 38     | 87      | 47     | NEUTRAL      | +29     | ±4%            |
| 8              | SPCX     | 65.2        | 73       | 66     | 58      | N/A    | NEUTRAL      | -2      | ±5%            |
| 9              | HIVE     | 62.7        | 19       | 20     | 100     | 20     | CONFLICT     | +37     | —              |
| 10             | IONQ     | 61.7        | 39       | 40     | 81      | 42     | NEUTRAL      | +8      | ±9%            |
| 11             | AVGO     | 60.3        | 91       | 75     | 35      | 94     | NEUTRAL      | -6      | ±5%            |
| 12             | TSLA     | 60.0        | 62       | 53     | 58      | 72     | NEUTRAL      | -9      | ±5%            |
| 13             | INTC     | 59.8        | 41       | 51     | 76      | 34     | CONFLICT     | +3      | ±9%            |
| 14             | AI       | 59.8        | 17       | 24     | 96      | 14     | CONFLICT     | -7      | —              |
| 15             | SNDK     | 58.8        | 52       | 55     | 65      | 48     | NEUTRAL      | -5      | ±10%           |
| 16             | TLT      | 54.2        | 61       | 53     | 49      | 65     | NEUTRAL      | -8      | ±1%            |
| 17             | SMR      | 53.7        | 2        | 3      | 98      | 1      | CONFLICT     | -4      | —              |
| 18             | QQQ      | 53.3        | 70       | 65     | 39      | 62     | NEUTRAL      | +7      | ±2%            |
| 19             | NVDA     | 52.9        | 34       | 46     | 69      | 31     | CONFLICT     | +9      | ±6%            |
| 20             | QBTS     | 51.0        | 14       | 10     | 82      | 18     | CONFLICT     | -11     | —              |
| 21             | RGTI     | 50.7        | 25       | 28     | 73      | 28     | CONFLICT     | -7      | —              |
| 22             | SPY      | 50.7        | 78       | 74     | 27      | 77     | CONFLICT     | +2      | ±2%            |
| 23             | MSTR     | 49.1        | 23       | 35     | 71      | 16     | CONFLICT     | -12     | ±10%           |
| 24             | EOSE     | 47.8        | 9        | 12     | 80      | 10     | CONFLICT     | -12     | —              |
| 25             | CLSK     | 47.4        | 11       | 15     | 78      | 8      | CONFLICT     | -4      | —              |
| 26             | MARA     | 47.2        | 16       | 18     | 74      | 12     | CONFLICT     | 0       | —              |
| 27             | OPEN     | 47.0        | 3        | 4      | 84      | 6      | CONFLICT     | +23     | —              |
| 28             | NFLX     | 46.9        | 44       | 44     | 49      | 43     | NEUTRAL      | +14     | ±6%            |
| 29             | CIFR     | 45.3        | 12       | 16     | 73      | 7      | CONFLICT     | -12     | —              |
| 30             | SLV      | 42.8        | 22       | 22     | 61      | 27     | NEUTRAL      | +15     | ±5%            |
| 31             | GLD      | 42.6        | 45       | 46     | 40      | 43     | NEUTRAL      | +2      | ±3%            |
| 32             | XLU      | 41.9        | 84       | 68     | 6       | 85     | CONFLICT     | +6      | —              |
| 33             | SMCI     | 41.3        | 47       | 51     | 37      | 40     | NEUTRAL      | -13     | ±8%            |
| 34             | MRVL     | 41.2        | 64       | 60     | 22      | 66     | NEUTRAL      | -12     | ±7%            |
| 35             | ARM      | 40.8        | 50       | 58     | 33      | 45     | NEUTRAL      | -4      | ±8%            |
| 36             | TSM      | 40.7        | 56       | 61     | 27      | 47     | NEUTRAL      | +1      | ±5%            |
| 37             | COIN     | 39.3        | 20       | 23     | 55      | 19     | NEUTRAL      | +12     | ±8%            |
| 38             | XLF      | 38.9        | 83       | 67     | 2       | 85     | CONFLICT     | +1      | —              |
| 39             | SMH      | 38.1        | 53       | 57     | 25      | 49     | NEUTRAL      | +5      | ±5%            |
| 40             | ETHA     | 34.2        | 33       | 46     | 35      | 29     | NEUTRAL      | +8      | ±7%            |
| 41             | IREN     | 33.6        | 5        | 14     | 58      | 3      | NEUTRAL      | -7      | ±13%           |
| 42             | WULF     | 32.8        | 30       | 42     | 35      | 30     | NEUTRAL      | -13     | ±11%           |
| 43             | OKLO     | 32.8        | 6        | 9      | 55      | 12     | NEUTRAL      | +4      | —              |
| 44             | QCOM     | 32.7        | 55       | 52     | 14      | 55     | NEUTRAL      | -14     | ±5%            |
| 45             | BABA     | 31.4        | 38       | 45     | 26      | 36     | NEUTRAL      | -4      | ±5%            |
| 46             | GOOG     | 30.1        | 36       | 33     | 25      | 45     | NEUTRAL      | -19     | ±4%            |
| 47             | RKLB     | 28.7        | 27       | 28     | 31      | 38     | NEUTRAL      | -24     | ±8%            |
| 48             | CRWV     | 23.8        | 31       | 43     | 17      | 30     | NEUTRAL      | -13     | ±10%           |
| 49             | HIMS     | 21.6        | 8        | 11     | 33      | 12     | NEUTRAL      | -6      | —              |
| 50             | IBIT     | 18.7        | 28       | 43     | 11      | 26     | NEUTRAL      | -10     | ±6%            |
| —              | XLE      | 71.5†       | 97       | 90     | N/A     | 88     | NEUTRAL      | ·       | —              |
| —              | XLV      | 70.8†       | 95       | 84     | N/A     | 90     | NEUTRAL      | ·       | —              |
| —              | XLP      | 70.1†       | 94       | 82     | N/A     | 91     | NEUTRAL      | ·       | —              |
| —              | XLRE     | 67.2†       | 88       | 72     | N/A     | 89     | NEUTRAL      | ·       | —              |
| —              | XLB      | 66.5†       | 86       | 81     | N/A     | 74     | NEUTRAL      | ·       | —              |
| —              | XLY      | 64.4†       | 81       | 66     | N/A     | 86     | NEUTRAL      | ·       | —              |
| —              | BIL      | 63.6†       | 80       | 80     | N/A     | 72     | NEUTRAL      | ·       | —              |
| —              | XLC      | 62.2†       | 77       | 70     | N/A     | 79     | NEUTRAL      | ·       | —              |
| —              | XLI      | 60.1†       | 72       | 61     | N/A     | 71     | NEUTRAL      | ·       | —              |
| —              | HYG      | 57.9†       | 67       | 58     | N/A     | 68     | NEUTRAL      | ·       | —              |
| —              | XLK      | 57.2†       | 66       | 68     | N/A     | 58     | NEUTRAL      | ·       | —              |
| —              | LQD      | 54.3†       | 59       | 49     | N/A     | 64     | NEUTRAL      | ·       | —              |
| —              | IWM      | 53.6†       | 58       | 54     | N/A     | 57     | NEUTRAL      | ·       | —              |
| —              | CPER     | 49.3†       | 48       | 54     | N/A     | 48     | NEUTRAL      | ·       | —              |
| —              | AAPX     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ANT      | N/A         | N/A      | N/A    | 21      | N/A    | INSUFFICIENT | ·       | ±8%            |
| —              | NVDU     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | NVDX     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | TSLL     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^GSPC    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^SKEW    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^VIX     | N/A         | N/A      | N/A    | 16      | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^VIX3M   | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^VVIX    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |

_† no flow reading; flow counted as neutral in the composite, so the name is not ranked (—) and never a rank mover._

_Exp. 5d move: the typical size of a 5-session move priced by the options (0.8 × ATM IV × √(5/252)); size, not direction._

_Expected-move check (2026-12-24): actual 5-session moves averaged 0.87 of the one-sd implied move over the last 60 resolved sessions (fair 0.80; warn outside 0.65–0.95)._

## Sector Rotation / Relative Strength (top 15)

| Ticker   |   RS Rating |   Rel Str 63d | RS New-High   | Dual-Mom   |
|:---------|------------:|--------------:|:--------------|:-----------|
| CRWD     |          99 |           6.8 | Yes           | above cash |
| NET      |          97 |          24.1 | Yes           | above cash |
| AAPL     |          96 |           6.2 | No            | above cash |
| AMZN     |          94 |          13.1 | No            | above cash |
| XLE      |          93 |           6.6 | No            | above cash |
| AVGO     |          91 |          16.3 | No            | above cash |
| XLV      |          90 |          11.7 | No            | above cash |
| XLP      |          88 |          14.4 | No            | above cash |
| XLRE     |          86 |          13.3 | No            | above cash |
| XLF      |          85 |           8.2 | No            | below cash |
| XLY      |          83 |          12.4 | No            | below cash |
| MRVL     |          82 |         -36.2 | No            | above cash |
| XLU      |          80 |          13.9 | No            | below cash |
| UNH      |          78 |          -0.2 | No            | above cash |
| XLC      |          77 |           7.5 | No            | below cash |

## Option Skew — Extremes (top/bottom 8)

_Board-wide: protection demand in its usual range across the board (typical name z -0.6 vs its own norm; of the 33 names with a fit tonight and 10+ prior sessions; 2 fitted with shorter history left out: 0 at z +1 or more, 4 at −1 or less). Hedging arrows are measured net of this move._

| Ticker   | Group    | Tilt             | Skew25 (vol pts)   | 90-110   | ATM IV %   | Skew/IV   | 1d Skew25   | 1d Skew/IV   | Hedging                       | z    | Flow        | Positioning   |
|:---------|:---------|:-----------------|:-------------------|:---------|:-----------|:----------|:------------|:-------------|:------------------------------|:-----|:------------|:--------------|
| SPY      | top 8    | put-skewed       | 4.9                | 11.1     | 13.6       | 0.36      | +0.7        | +0.02        | hedging building ↑            | +1.1 | Neutral -3  |               |
| QQQ      | top 8    | put-skewed       | 6.0                | 12.7     | 19.9       | 0.30      | +0.6        | +0.01        | hedging building ↑            | +1.5 | Neutral -7  |               |
| AAPL     | top 8    | put-skewed       | 4.5                | 7.2      | 24.2       | 0.19      | +1.3        | +0.05        | steady →                      | +0.3 | Neutral +12 |               |
| SMH      | top 8    | put-skewed       | 7.0                | 8.2      | 43.9       | 0.16      | +1.2        | +0.02        | steady →                      | +0.7 | Neutral -3  |               |
| IBIT     | top 8    | put-skewed       | 7.5                | 7.5      | 56.0       | 0.13      | +0.1        | 0.00         | steady →                      | -0.4 | Bear -27    |               |
| AMZN     | top 8    | put-skewed       | 3.7                | 6.8      | 30.7       | 0.12      | +0.2        | 0.00         | steady →                      | +0.1 | Neutral -2  |               |
| AVGO     | top 8    | put-skewed       | 3.9                | 5.2      | 42.6       | 0.09      | -0.6        | -0.02        | steady →                      | 0.0  | Neutral +16 |               |
| TSLA     | top 8    | put-skewed       | 4.3                | 5.0      | 48.2       | 0.09      | +1.3        | +0.02        | steady → ~ (vol-level effect) | 0.0  | Neutral -5  |               |
| IONQ     | bottom 8 | call-skewed      | -3.5               | N/A      | 81.0       | -0.04     | -4.4        | -0.06        | steady →                      | +0.1 | Neutral -3  |               |
| TLT      | bottom 8 | call-skewed      | -0.5               | -0.8     | 10.7       | -0.04     | +0.5        | +0.05        | steady →                      | +0.8 | Bull +39    |               |
| SLV      | bottom 8 | least put-skewed | 0.7                | 1.3      | 44.9       | 0.01      | +0.2        | 0.00         | steady →                      | 0.0  | Neutral -3  |               |
| UNH      | bottom 8 | put-skewed       | 0.9                | 1.7      | 41.3       | 0.02      | -1.2        | -0.03        | hedging easing ↓              | -1.6 | Neutral +8  |               |
| SNDK     | bottom 8 | put-skewed       | 2.0                | 2.0      | 90.2       | 0.02      | +0.2        | 0.00         | steady →                      | -0.2 | Neutral -3  |               |
| BABA     | bottom 8 | put-skewed       | 0.9                | N/A      | 40.8       | 0.02      | +1.7        | +0.04        | steady →                      | +0.3 | Neutral +2  |               |
| WULF     | bottom 8 | put-skewed       | 2.4                | 2.8      | 93.6       | 0.03      | -3.6        | -0.04        | steady →                      | -0.6 | Neutral +5  |               |
| INTC     | bottom 8 | put-skewed       | 2.5                | 3.0      | 78.3       | 0.03      | +0.2        | 0.00         | steady →                      | -0.2 | Neutral +3  |               |

_35 of 56 tickers had a fittable smile. Skew25 = how much more an out-of-the-money put costs than the matching out-of-the-money call, in vol points, at a constant 30-day tenor, re-derived from bid/ask mids (Yahoo's own IV field is not used). Positive = puts richer, the normal state — so read the *ranking*, not the level. Tilt is by sign: call-skewed = Skew/IV below 0; least put-skewed = 0 to 0.02; put-skewed above. Hedging = tonight's Skew/IV against the name's own previous 20 sessions (z = standard deviations from that average), net of the typical name's move tonight (the Board-wide line above): building when z is at least +1, easing at −1 or below, else steady (building also needs the 1d Skew25 change above zero); n/a until 10 prior sessions exist. It describes protection demand, not a price forecast. 1d = change since the name's previous session. A Hedging arrow marked ~ (vol-level effect) means Skew/IV and Skew25 moved in opposite directions: the ratio moved because ATM IV moved, not because put premium did._

## Mega-Cap Tech Skew

| Ticker   | Skew25 (vol pts)   | 90-110   | ATM IV %   | Skew/IV   | Rank     | Read           | Hedging                       | z    | Flow        | Positioning   |
|:---------|:-------------------|:---------|:-----------|:----------|:---------|:---------------|:------------------------------|:-----|:------------|:--------------|
| NVDA     | 3.8                | 4.4      | 49.3       | 0.08      | 11 of 35 | put-skewed     | steady →                      | +0.2 | Neutral +14 |               |
| AAPL     | 4.5                | 7.2      | 24.2       | 0.19      | 3 of 35  | steep put skew | steady →                      | +0.3 | Neutral +12 |               |
| AMZN     | 3.7                | 6.8      | 30.7       | 0.12      | 6 of 35  | steep put skew | steady →                      | +0.1 | Neutral -2  |               |
| GOOGL    | 2.2                | 3.4      | 33.0       | 0.07      | 14 of 35 | put-skewed     | steady →                      | +0.1 | Neutral +0  |               |
| TSLA     | 4.3                | 5.0      | 48.2       | 0.09      | 8 of 35  | steep put skew | steady → ~ (vol-level effect) | 0.0  | Neutral -5  |               |
| AVGO     | 3.9                | 5.2      | 42.6       | 0.09      | 7 of 35  | steep put skew | steady →                      | 0.0  | Neutral +16 |               |

_Mega-cap tech: 6 of 6 fitted · median Skew/IV 0.09 vs 0.05 for the other names · richer downside protection than the rest of the board · steepest: AAPL, AMZN, TSLA, AVGO._ _Steep put skew = put-skewed and in the top quarter of the board (rank 9 or better of 35)._

_Flow = premium-weighted flow score: 100 × (bought calls + sold puts − sold calls − bought puts) ÷ total out-of-the-money premium, sides estimated from the last trade against bid/ask (a last trade outside the closing quote is left unsigned); Bull at +20 or more, Bear at −20 or less. Positioning: defensive = hedging building with Bear flow; speculative = hedging easing with Bull flow; blank otherwise. Positioning describes what is being hedged and flowed tonight. It is not a price forecast._

## Stretch & Reversal Watch (experimental)

| Watch                      | Tonight                                                                                                                                                                     | Flagged   | Backtest (before live)                                                            | Live since 2026-11-06                                                             | Vs similar-vol names           |
|:---------------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:----------|:----------------------------------------------------------------------------------|:----------------------------------------------------------------------------------|:-------------------------------|
| hedging unwinding          | UNH (z -1.6)                                                                                                                                                                | 1 of 33   | 205 flags · +1.7% vs avg name · 60% beat it                                       | 27 flags, 12 distinct · +1.8% vs avg name · 58% beat it                           | +1.3% before live · -1.5% live |
| quiet rally (experimental) | EOSE (+23%, z 1.0, turnover 0.4×, not crowded, fade not yet active, 1d -6.2%), IREN (+6%, z 0.3, sector-rel +4%, turnover 0.6×, not crowded, fade not yet active, 1d -7.6%) | 2 of 33   | in-sample (frozen to 12-23): 171 distinct · -1.2% vs similar-vol (-2.5% to -0.1%) | since 2026-12-28: none resolved yet                                               | test: 0 of 40 live flags       |
| busy rally (experimental)  | none                                                                                                                                                                        | 0 of 33   | in-sample (frozen to 12-23): 77 distinct · +1.0% vs similar-vol (-0.7% to +2.7%)  | since 2026-12-28: none resolved yet                                               | no test set                    |
| washed out                 | none                                                                                                                                                                        | 0 of 33   | 118 flags · -0.1% vs avg name · 57% beat it (no edge so far)                      | 61 flags, 34 distinct · +3.1% vs avg name · 53% beat it                           | +0.2% before live · +2.4% live |
| puts closing               | NET (100% puts), QBTS (100% puts), IONQ (100% puts), QQQ (92% puts), ANT (92% puts)                                                                                         | 9 of 45   | 858 flags · +0.7% vs avg name · 56% beat it (to 2026-11-16)                       | 143 flags, 51 distinct · +0.4% vs avg name · 53% beat it (counts from 2026-11-16) | +0.4% before live · -1.3% live |

_Records as of 2026-12-22 (the latest flag night whose 5-session outcome is known; a flag resolves 5 clean sessions later, bad snapshots skipped). Backtest records are frozen (records/prelive_frozen.json). Live: a name flagged again within 5 sessions counts once (distinct); the stats are over the distinct flags. Vs similar-vol names: the same distinct flags against the average of names within 20 percentile points of the same 20-session volatility; the weak tag is judged on these._

_Quiet / busy rally left out tonight: 0 stretched-up ETFs (too few similar-volatility peers to score) and 3 single stocks with no turnover reading._

_Experimental, not proven. Hedging unwinding = tonight's Skew/IV at z -1.5 or lower against the name's own norm, net of the board (as the Hedging column): protection being sold off. Quiet rally / busy rally = a single stock up 5% or more over the last 5 sessions, with options turnover below / at or above 1.2× (both experimental; their in-sample record is every distinct flag before the live start, against names of similar volatility, with a night-resampled 95% interval; quiet rally is removed from the email if its first 40 live flags average zero or more, or if the interval of its first 160 is not wholly below zero); z = that move over its 20-session realised vol, sector-rel = against its sector ETF, turnover = 5-session options premium over its 60-session average, crowded = at least 2 of: least put-skewed, hedging easing (z −1 or lower), Bull flow; fade active = the first down night with a 10+ rank drop while z is 1.5 or more. Washed out = down 5% or more with hedging at z +2 or more on its own norm. Puts closing = the fifth of names where puts made up most of the out-of-the-money positions closed in the previous session (volume matched against the drop in open interest): protection taken off. The record columns score each past flag 5 sessions later against the average name that night (prices from the option chains' implied forwards). The backtest is in-sample: the thresholds were picked on that same history, so it flatters the flags; the live column counts only flags raised since this block was added and is the one that matters. If the live record does not hold up, the block goes. Not a price forecast._

## Research detectors (not promoted)

- BOUNCE SETUP: unwind after stress (fired 12-17; stress peak 12-10)
- Call-skewed breadth 3% of 32 names (60-session pct 34%), speculative 0% · IONQ call-skewed 1 night (INVERTED, INFORMED-LIKE); ARM (INFORMED-LIKE); AVGO (INFORMED-LIKE); GLD (INFORMED-LIKE); GOOG (INFORMED-LIKE); HIMS (INFORMED-LIKE) · entering inverted: IONQ · leaving inverted: TLT

_Research only: these detectors are scored in reports/research/summary.md and reach the email only once their record passes the promotion rule (n ≥ 30 distinct events, CI clear of 0, same sign as before live). Setup readings are early by design; the trigger is the timing signal. Describes positioning, not a price forecast._

## Rank v2 (shadow, unproven)

_Shadow rank under test (docs/ranking-v2.md): trend with the volatility tilt removed, smoothed over ~3 sessions; flow has no weight (Flow% shown only). Stocks and ETFs are ranked separately. It replaces nothing until it passes the promotion rule fixed in advance. Describes positioning; not a price forecast._

**Single stocks**

| v2 (of 35)   | Ticker   | Strength rank   | Trend%   | Vol 20d   | Flow% (not used)   |
|:-------------|:---------|:----------------|:---------|:----------|:-------------------|
| 1            | NET      | 4               | 100      | 5.1%      | 44                 |
| 2            | SNDK     | 15              | 52       | 6.4%      | 65                 |
| 3            | MRVL     | 34              | 64       | 5.0%      | 22                 |
| 4            | RIOT     | 2               | 69       | 6.4%      | 80                 |
| 5            | AVGO     | 11              | 91       | 4.0%      | 35                 |
| 6            | CRWD     | 1               | 98       | 3.7%      | 63                 |
| 7            | TSLA     | 12              | 62       | 4.6%      | 58                 |
| 8            | ARM      | 35              | 50       | 5.5%      | 33                 |
| 9            | AAPL     | 6               | 92       | 1.4%      | 47                 |
| 10           | AMZN     | 3               | 89       | 1.8%      | 57                 |
| 11           | UNH      | 5               | 75       | 1.4%      | 63                 |
| 12           | IONQ     | 10              | 39       | 8.1%      | 81                 |
| 13           | TSM      | 36              | 56       | 3.1%      | 27                 |
| 14           | QCOM     | 44              | 55       | 3.6%      | 14                 |
| 15           | RGTI     | 21              | 25       | 8.9%      | 73                 |
| 16           | WULF     | 42              | 30       | 8.5%      | 35                 |
| 17           | CRWV     | 48              | 31       | 8.1%      | 17                 |
| 18           | SMCI     | 33              | 47       | 4.9%      | 37                 |
| 19           | NVDA     | 19              | 34       | 4.3%      | 69                 |
| 20           | INTC     | 13              | 41       | 4.5%      | 76                 |
| 21           | RKLB     | 47              | 27       | 5.4%      | 31                 |
| 22           | QBTS     | 20              | 14       | 8.6%      | 82                 |
| 23           | GOOGL    | 7               | 42       | 2.3%      | 87                 |
| 24           | MARA     | 26              | 16       | 8.1%      | 74                 |
| 25           | EOSE     | 24              | 9        | 9.9%      | 80                 |
| 26           | MSTR     | 23              | 23       | 6.4%      | 71                 |
| 27           | CIFR     | 29              | 12       | 8.5%      | 73                 |
| 28           | NFLX     | 28              | 44       | 2.0%      | 49                 |
| 29           | GOOG     | 46              | 36       | 2.3%      | 25                 |
| 30           | BABA     | 45              | 38       | 1.8%      | 26                 |
| 31           | COIN     | 37              | 20       | 5.2%      | 55                 |
| 32           | IREN     | 41              | 5        | 8.1%      | 58                 |
| 33           | OKLO     | 43              | 6        | 5.8%      | 55                 |
| 34           | SMR      | 17              | 2        | 6.3%      | 98                 |
| 35           | HIMS     | 49              | 8        | 3.1%      | 33                 |

**ETFs (ranked among ETFs only)**

| v2 (of 9)   | Ticker   | Strength rank   | Trend%   | Vol 20d   | Flow% (not used)   |
|:------------|:---------|:----------------|:---------|:----------|:-------------------|
| 1           | SPY      | 22              | 78       | 1.3%      | 27                 |
| 2           | QQQ      | 18              | 70       | 1.8%      | 39                 |
| 3           | SMH      | 39              | 53       | 3.5%      | 25                 |
| 4           | XLF      | 38              | 83       | 1.0%      | 2                  |
| 5           | ETHA     | 40              | 33       | 3.8%      | 35                 |
| 6           | IBIT     | 50              | 28       | 4.5%      | 11                 |
| 7           | TLT      | 16              | 61       | 0.7%      | 49                 |
| 8           | GLD      | 31              | 45       | 1.5%      | 40                 |
| 9           | SLV      | 30              | 22       | 3.1%      | 61                 |


---

# Flow Detail

## T4 — OTM Flow Summary (ranked by OTM Call/Put premium ratio)

|   Rank | Ticker   |   Premium Ratio |   Premium Ratio All |   Total Call Premium |   Total Put Premium |   Net Signed Premium |   Close Price | 1-Day Return   | 1-Week Return   | % Close to MA20   | % Close to MA50   | % Close to High   | % Close to Low   |   52 Week High |   52 Week Low |   MA20 | MA50   |
|-------:|:---------|----------------:|--------------------:|---------------------:|--------------------:|---------------------:|--------------:|:---------------|:----------------|:------------------|:------------------|:------------------|:-----------------|---------------:|--------------:|-------:|:-------|
|      1 | RIOT     |           10.51 |                1.72 |            2,984,443 |             284,090 |             -666,894 |         17    | -4.55%         | -1.39%          | -4.46%            | 2.27%             | -43.93%           | 47.83%           |          30.32 |         11.5  |  17.79 | 16.62  |
|      2 | GOOGL    |            7.1  |                0.27 |           75,486,431 |          10,626,662 |               52,942 |        282.05 | -1.23%         | -2.71%          | -0.02%            | -2.44%            | -30.97%           | 8.90%            |         408.61 |        259    | 282.11 | 289.10 |
|      3 | CIFR     |            6.26 |               10.8  |              545,898 |              87,178 |             -326,752 |          6.41 | -6.42%         | -3.61%          | -7.94%            | -8.31%            | -78.73%           | 31.08%           |          30.14 |          4.89 |   6.96 | 6.99   |
|      4 | IONQ     |            5.04 |                5.76 |            3,050,431 |             605,541 |              -93,363 |         33.92 | 5.83%          | 3.73%           | 7.26%             | 13.53%            | -53.94%           | 67.26%           |          73.65 |         20.28 |  31.62 | 29.88  |
|      5 | INTC     |            3.96 |                0.03 |           16,576,797 |           4,186,769 |              690,036 |         56.57 | -1.62%         | -0.53%          | -0.44%            | -9.91%            | -60.26%           | 53.43%           |         142.35 |         36.87 |  56.82 | 62.79  |
|      6 | UNH      |            3.92 |                1.49 |            5,318,962 |           1,357,669 |              528,933 |        349.5  | -1.23%         | 1.57%           | -0.33%            | -6.37%            | -24.29%           | 36.54%           |         461.62 |        255.97 | 350.65 | 373.28 |
|      7 | SNDK     |            3.19 |                0.03 |           23,374,167 |           7,326,668 |           -1,053,172 |         85.55 | -1.12%         | -0.91%          | -4.98%            | -21.08%           | -70.93%           | 190.94%          |         294.3  |         29.41 |  90.03 | 108.40 |
|      8 | MSTR     |            3.16 |                0.09 |           15,534,640 |           4,917,600 |            5,024,066 |         62.42 | -0.30%         | 1.48%           | -1.41%            | -34.39%           | -68.31%           | 20.85%           |         197    |         51.65 |  63.31 | 95.14  |
|      9 | IREN     |            2.7  |                0.12 |            3,364,702 |           1,248,384 |              125,998 |         13.04 | -7.65%         | 5.67%           | -3.46%            | -25.30%           | -81.56%           | 17.80%           |          70.71 |         11.07 |  13.51 | 17.46  |
|     10 | NVDA     |            2.57 |                0.03 |           83,900,847 |          32,651,141 |           16,379,814 |        136.67 | -2.46%         | 1.29%           | 0.84%             | -15.95%           | -43.84%           | 15.58%           |         243.37 |        118.25 | 135.53 | 162.61 |
|     11 | CRWD     |            2.53 |                2.07 |           21,983,445 |           8,703,147 |              527,119 |        272.1  | 3.41%          | 7.35%           | 8.74%             | 12.97%            | -5.19%            | 217.58%          |         286.99 |         85.68 | 250.22 | 240.87 |
|     12 | SLV      |            2.21 |                0.01 |            3,278,945 |           1,480,704 |             -160,447 |         36.42 | -1.78%         | -2.67%          | -6.77%            | -13.97%           | -66.84%           | 5.63%            |         109.83 |         34.48 |  39.06 | 42.34  |
|     13 | NFLX     |            1.95 |                7.41 |            4,071,197 |           2,090,225 |              659,562 |         62.28 | -1.19%         | -1.46%          | 1.74%             | 0.56%             | -42.84%           | 10.11%           |         108.95 |         56.56 |  61.22 | 61.93  |
|     14 | COIN     |            1.89 |                0.03 |            6,459,946 |           3,418,745 |           -3,223,139 |         93.3  | -3.22%         | -3.89%          | -3.78%            | -21.84%           | -64.53%           | 10.15%           |         263.07 |         84.7  |  96.96 | 119.37 |
|     15 | TSLA     |            1.81 |                3.44 |           49,599,627 |          27,364,717 |           -3,616,186 |        387.54 | 0.86%          | -1.18%          | 1.59%             | 0.81%             | -15.45%           | 30.32%           |         458.34 |        297.38 | 381.47 | 384.42 |
|     16 | SPCX     |            1.67 |                0.36 |           29,120,951 |          17,465,228 |              680,983 |        151    | -2.27%         | 0.43%           | 3.50%             | 6.39%             | -33.08%           | 44.04%           |         225.64 |        104.83 | 145.89 | 141.93 |
|     17 | AMZN     |            1.65 |                1.64 |           22,081,257 |          13,366,773 |             -857,884 |        271.84 | -0.78%         | -0.36%          | 3.79%             | 5.06%             | -5.35%            | 38.69%           |         287.2  |        196    | 261.92 | 258.75 |
|     18 | NET      |            1.51 |                2.02 |           13,523,296 |           8,974,922 |           -1,034,231 |        417.01 | 4.90%          | 7.31%           | 13.51%            | 28.05%            | -2.60%            | 162.55%          |         428.14 |        158.83 | 367.38 | 325.67 |
|     19 | SMCI     |            1.49 |                1.38 |              990,562 |             666,171 |               35,856 |         26.07 | -1.03%         | 0.35%           | 5.81%             | -3.38%            | -49.28%           | 33.83%           |          51.4  |         19.48 |  24.64 | 26.98  |
|     20 | TLT      |            1.48 |                0.1  |            2,265,870 |           1,528,675 |            1,496,116 |         79.17 | -0.35%         | -0.89%          | -1.68%            | -2.06%            | -12.87%           | 3.58%            |          90.86 |         76.43 |  80.53 | 80.84  |
|     21 | GLD      |            1.47 |                0.01 |            8,381,400 |           5,710,901 |               43,357 |        322.23 | -0.62%         | -2.26%          | -4.25%            | -7.48%            | -36.78%           | 2.63%            |         509.7  |        313.96 | 336.54 | 348.29 |
|     21 | WULF     |            1.47 |                0.15 |              435,953 |             295,830 |               36,295 |          9.79 | -7.73%         | -1.31%          | -7.20%            | -13.34%           | -67.19%           | 18.52%           |          29.84 |          8.26 |  10.55 | 11.30  |
|     23 | AAPL     |            1.46 |                0.98 |           16,041,115 |          10,975,332 |            3,161,170 |        339.98 | -1.00%         | -0.46%          | -0.47%            | -1.64%            | -5.78%            | 39.67%           |         360.83 |        243.42 | 341.59 | 345.66 |
|     24 | AVGO     |            1.22 |                1.58 |           14,065,281 |          11,560,785 |            4,059,660 |        393.69 | -1.08%         | 1.22%           | 8.83%             | 15.16%            | -20.47%           | 41.62%           |         495    |        278    | 361.76 | 341.88 |
|     25 | RKLB     |            1.18 |                0.01 |            1,491,843 |           1,263,573 |             -279,745 |         53.46 | -0.39%         | -4.94%          | -5.69%            | -3.36%            | -64.60%           | 26.92%           |         151    |         42.12 |  56.69 | 55.32  |
|     26 | TSM      |            1.16 |                0.03 |            6,278,794 |           5,399,171 |             -313,981 |        341.38 | -0.35%         | -1.65%          | -1.07%            | -8.12%            | -29.97%           | 12.51%           |         487.47 |        303.43 | 345.07 | 371.54 |
|     27 | ARM      |            1.1  |                0    |            3,039,533 |           2,753,891 |             -148,347 |        175.4  | -2.44%         | -6.27%          | 1.44%             | -5.02%            | -61.25%           | 75.36%           |         452.7  |        100.02 | 172.92 | 184.67 |
|     28 | MRVL     |            1.08 |                0.07 |            3,656,293 |           3,398,746 |             -625,806 |        157.96 | -1.04%         | -2.21%          | 0.05%             | -5.55%            | -52.12%           | 123.45%          |         329.88 |         70.69 | 157.88 | 167.24 |
|     28 | QQQ      |            1.08 |                0.36 |          140,964,207 |         130,948,840 |          -18,821,734 |        669.63 | -0.75%         | 0.07%           | 1.58%             | -0.08%            | -12.22%           | 20.52%           |         762.86 |        555.6  | 659.22 | 670.18 |
|     30 | BABA     |            0.93 |                0.01 |            1,047,846 |           1,131,869 |               54,302 |         81.58 | -0.12%         | -3.63%          | -3.97%            | -11.04%           | -54.95%           | 0.77%            |         181.1  |         80.96 |  84.95 | 91.70  |
|     31 | GOOG     |            0.83 |                0.12 |            6,673,397 |           8,085,267 |               36,951 |        278.39 | -1.19%         | -2.67%          | 0.07%             | -2.68%            | -31.17%           | 8.82%            |         404.47 |        255.82 | 278.2  | 286.05 |
|     32 | ANT      |            0.79 |                2.44 |           44,284,856 |          56,177,939 |           -2,609,342 |        153.37 | 2.02%          | 11.26%          | 14.53%            | N/A               | -5.25%            | 107.68%          |         161.87 |         73.85 | 133.91 | N/A    |
|     33 | CRWV     |            0.71 |                0.2  |            3,683,928 |           5,204,784 |              -77,244 |         53.82 | -4.68%         | 2.97%           | 7.70%             | 5.66%             | -61.07%           | 43.90%           |         138.25 |         37.4  |  49.97 | 50.94  |
|     34 | SPY      |            0.7  |                0.18 |          128,016,001 |         181,799,176 |           -8,325,605 |        729.61 | -0.90%         | 0.12%           | 0.96%             | -0.96%            | -6.65%            | 15.94%           |         781.62 |        629.28 | 722.66 | 736.67 |
|     35 | SMH      |            0.59 |                0.01 |            6,127,152 |          10,399,369 |             -465,612 |        437.14 | -1.55%         | -1.51%          | -0.95%            | -7.13%            | -34.93%           | 21.48%           |         671.83 |        359.86 | 441.33 | 470.72 |
|     36 | IBIT     |            0.24 |                0.06 |            3,857,294 |          15,783,980 |           -5,254,242 |         27.3  | 0.70%          | 2.67%           | 0.49%             | -22.44%           | -50.90%           | 13.66%           |          55.6  |         24.02 |  27.17 | 35.20  |
|     37 | XLF      |            0.18 |                0.13 |              254,185 |           1,426,657 |               31,810 |         55.43 | -0.96%         | 0.33%           | 0.23%             | -1.48%            | -7.68%            | 16.28%           |          60.04 |         47.67 |  55.3  | 56.26  |
|     38 | ^VIX     |            0.02 |                0.7  |           36,144,491 |             640,275 |                    0 |         16.82 | 8.17%          | -3.05%          | -15.48%           | -20.68%           | -57.98%           | 21.88%           |          40.03 |         13.8  |  19.9  | 21.20  |

## T2 — Premium Ratio Leaderboard (all strikes, call subtotal ≥ $1,000,000)

|   Rank | Ticker   |   Premium Ratio |   Call Volume |   Call Premium |   Put Volume |   Put Premium |
|-------:|:---------|----------------:|--------------:|---------------:|-------------:|--------------:|
|      1 | NFLX     |            7.41 |        63,694 |    131,970,518 |        8,300 |    17,806,750 |
|      2 | IONQ     |            5.76 |        23,856 |      2,621,978 |        3,361 |       455,181 |
|      3 | TSLA     |            3.44 |       202,976 |     66,741,736 |       34,767 |    19,386,310 |
|      4 | ANT      |            2.44 |        36,890 |     63,855,950 |      130,199 |    26,130,726 |
|      5 | CRWD     |            2.07 |         7,154 |      8,556,325 |        6,883 |     4,131,720 |
|      6 | NET      |            2.02 |         3,790 |     10,277,886 |        5,080 |     5,100,175 |
|      7 | RIOT     |            1.72 |       133,458 |      2,450,428 |       11,432 |     1,426,913 |
|      8 | AMZN     |            1.64 |         8,660 |     16,052,734 |       18,030 |     9,778,680 |
|      9 | AVGO     |            1.58 |         6,850 |     10,525,210 |        3,710 |     6,661,670 |
|     10 | UNH      |            1.49 |         4,937 |      3,554,768 |        1,552 |     2,381,778 |
|     11 | AAPL     |            0.98 |        87,514 |      9,229,020 |       30,766 |     9,413,656 |
|     12 | ^VIX     |            0.7  |       163,654 |     18,213,406 |      101,273 |    25,918,036 |
|     13 | QQQ      |            0.36 |       453,677 |    106,538,760 |      501,527 |   295,407,266 |
|     13 | SPCX     |            0.36 |       148,316 |     24,814,210 |       16,956 |    68,356,720 |
|     15 | GOOGL    |            0.27 |        95,972 |     59,404,893 |       28,291 |   222,182,355 |
|     16 | CRWV     |            0.2  |         4,619 |      3,297,010 |        3,652 |    16,474,530 |
|     17 | SPY      |            0.18 |       763,432 |    115,725,761 |    1,424,805 |   658,083,156 |
|     18 | IREN     |            0.12 |        20,533 |      2,076,931 |        7,735 |    17,360,619 |
|     18 | GOOG     |            0.12 |         4,259 |      2,138,365 |        3,287 |    17,733,495 |
|     20 | TLT      |            0.1  |        31,206 |      1,296,425 |       14,230 |    12,441,120 |
|     21 | MSTR     |            0.09 |        48,642 |      9,711,666 |       12,378 |   104,069,860 |
|     22 | MRVL     |            0.07 |         1,659 |      4,467,174 |        6,075 |    61,950,375 |
|     23 | IBIT     |            0.06 |        32,085 |      2,024,575 |      217,108 |    33,577,318 |
|     24 | INTC     |            0.03 |        39,792 |     12,450,610 |       86,931 |   377,270,410 |
|     24 | SNDK     |            0.03 |        14,909 |     12,503,450 |       49,316 |   456,604,110 |
|     24 | TSM      |            0.03 |         1,754 |      2,561,222 |        6,758 |    83,256,345 |
|     24 | COIN     |            0.03 |        22,797 |      5,253,676 |       17,898 |   199,319,955 |
|     24 | NVDA     |            0.03 |       209,671 |     31,072,496 |      191,891 | 1,083,389,446 |
|     29 | SMH      |            0.01 |         6,131 |      2,532,406 |       17,530 |   226,348,850 |
|     29 | GLD      |            0.01 |         6,114 |      2,720,373 |       37,328 |   312,663,450 |
|     29 | SLV      |            0.01 |         7,034 |      1,234,029 |       78,476 |   171,844,940 |
|     32 | ARM      |            0    |         4,297 |      2,069,050 |       38,506 |   636,791,591 |

## T1 — Top 4 Premiums per Ticker (rows ≥ $250,000)

| Ticker   | Call Contract        |   Call Volume |   Call Premium | Put Contract         |   Put Volume |   Put Premium |
|:---------|:---------------------|--------------:|---------------:|:---------------------|-------------:|--------------:|
| AAPL     | AAPL270115C00340000  |         4,280 |      2,824,800 | AAPL261230P00342500  |       15,989 |     4,317,030 |
| AAPL     | AAPL270115C00300000  |           649 |      2,670,635 | AAPL261231P00340000  |       14,371 |     1,925,714 |
| AAPL     | AAPL261231C00340000  |        11,590 |      1,958,710 | AAPL270104P00415000  |          222 |     1,668,552 |
| AAPL     | AAPL261230C00340000  |        70,995 |      1,774,875 | AAPL261231P00420000  |          184 |     1,502,360 |
| AMZN     | AMZN270219C00255000  |         2,000 |      5,130,000 | AMZN261230P00275000  |       11,289 |     3,556,035 |
| AMZN     | AMZN270219C00250000  |         1,381 |      4,148,524 | AMZN270115P00325000  |          450 |     2,441,250 |
| AMZN     | AMZN270108C00260000  |         2,510 |      3,396,030 | AMZN270219P00235000  |        5,841 |     2,015,145 |
| AMZN     | AMZN261231C00260000  |         2,769 |      3,378,180 | AMZN270115P00310000  |          450 |     1,766,250 |
| ANT      | ANT270108C00074000   |         2,520 |     20,026,440 | ANT261231P00150000   |       78,846 |     8,278,830 |
| ANT      | ANT270122C00071000   |         2,168 |     17,580,312 | ANT270115P00150000   |        8,291 |     6,019,266 |
| ANT      | ANT261231C00150000   |        30,620 |     14,085,200 | ANT270108P00150000   |       11,970 |     5,925,150 |
| ANT      | ANT270122C00075000   |         1,582 |     12,163,998 | ANT261231P00152500   |       31,092 |     5,907,480 |
| ARM      | ARM270108C00180000   |         1,984 |      1,111,040 | ARM270115P00360000   |       22,477 |   414,363,495 |
| ARM      | ARM270108C00185000   |         1,972 |        719,780 | ARM270115P00420000   |        5,801 |   141,793,843 |
| ARM      | ARM270115C00190000   |           271 |        130,080 | ARM270115P00250000   |        6,003 |    44,278,128 |
| ARM      | ARM270219C00185000   |            70 |        108,150 | ARM270115P00260000   |        4,225 |    36,356,125 |
| AVGO     | AVGO270219C00400000  |         1,683 |      3,988,710 | AVGO270219P00380000  |          993 |     1,762,575 |
| AVGO     | AVGO261231C00385000  |         3,390 |      3,362,880 | AVGO270219P00390000  |          776 |     1,718,840 |
| AVGO     | AVGO270115C00400000  |         1,451 |      1,625,120 | AVGO270219P00400000  |          613 |     1,639,775 |
| AVGO     | AVGO270115C00350000  |           326 |      1,548,500 | AVGO270115P00390000  |        1,328 |     1,540,480 |
| BABA     | BABA270219C00080000  |           687 |        449,985 | BABA270115P00120000  |       13,980 |    53,585,340 |
| BABA     | BABA270219C00090000  |           583 |        152,746 | BABA270115P00130000  |        9,665 |    46,710,945 |
| BABA     | BABA270108C00085000  |         1,340 |        113,900 | BABA270115P00115000  |        8,565 |    28,547,145 |
| BABA     | BABA270115C00085000  |           485 |         77,115 | BABA270115P00125000  |        2,655 |    11,498,805 |
| CIFR     | CIFR270219C00008000  |         5,185 |        295,545 | CIFR270115P00006000  |          760 |        27,360 |
| COIN     | COIN270108C00096000  |         9,088 |      2,590,080 | COIN270115P00250000  |        7,365 |   115,593,675 |
| COIN     | COIN270108C00100000  |         8,984 |      1,482,360 | COIN270115P00160000  |        7,233 |    48,171,780 |
| COIN     | COIN270115C00100000  |         2,507 |        742,072 | COIN270115P00210000  |        1,800 |    21,042,000 |
| COIN     | COIN261231C00092000  |         2,218 |        439,164 | COIN270115P00190000  |        1,500 |    14,512,500 |
| CRWD     | CRWD270115C00275000  |         2,857 |      3,414,115 | CRWD270219P00250000  |          999 |     1,263,735 |
| CRWD     | CRWD270108C00280000  |         2,817 |      1,774,710 | CRWD261231P00275000  |        1,975 |     1,165,250 |
| CRWD     | CRWD270219C00270000  |           667 |      1,700,850 | CRWD261231P00270000  |        3,520 |       880,000 |
| CRWD     | CRWD270219C00280000  |           813 |      1,666,650 | CRWD270219P00270000  |          389 |       822,735 |
| CRWV     | CRWV261231C00043000  |         2,210 |      2,251,990 | CRWV270115P00100000  |        2,102 |     9,753,280 |
| CRWV     | CRWV270219C00065000  |         1,542 |        508,860 | CRWV270115P00110000  |          600 |     3,381,000 |
| CRWV     | CRWV261231C00045000  |           307 |        270,160 | CRWV270115P00087500  |          500 |     1,700,000 |
| CRWV     | CRWV270219C00060000  |           560 |        266,000 | CRWV270115P00090000  |          450 |     1,640,250 |
| GLD      | GLD270115C00330000   |         3,483 |      1,375,785 | GLD270115P00425000   |       13,353 |   136,734,720 |
| GLD      | GLD270219C00320000   |           338 |        493,480 | GLD270115P00400000   |       11,102 |    85,929,480 |
| GLD      | GLD270219C00340000   |           752 |        450,448 | GLD261231P00400000   |        7,950 |    61,692,000 |
| GLD      | GLD270115C00335000   |         1,541 |        400,660 | GLD270115P00380000   |        4,923 |    28,307,250 |
| GOOG     | GOOG270219C00280000  |           392 |        648,760 | GOOG270115P00330000  |        1,100 |     5,786,000 |
| GOOG     | GOOG270115C00170000  |            51 |        555,900 | GOOG270115P00325000  |        1,001 |     4,749,745 |
| GOOG     | GOOG270115C00300000  |         3,771 |        490,230 | GOOG270219P00340000  |          586 |     3,735,750 |
| GOOG     | GOOG270115C00180000  |            45 |        443,475 | GOOG270115P00335000  |          600 |     3,462,000 |
| GOOGL    | GOOGL270219C00310000 |        46,031 |     31,899,483 | GOOGL270115P00360000 |       11,030 |    87,192,150 |
| GOOGL    | GOOGL270219C00320000 |        45,731 |     21,950,880 | GOOGL270115P00370000 |        7,000 |    62,335,000 |
| GOOGL    | GOOGL270219C00285000 |         2,152 |      3,486,240 | GOOGL270115P00350000 |        6,655 |    45,952,775 |
| GOOGL    | GOOGL270219C00300000 |         2,058 |      2,068,290 | GOOGL270115P00355000 |        3,606 |    26,702,430 |
| IBIT     | IBIT270115C00030000  |        22,234 |        800,424 | IBIT270115P00041000  |        7,757 |    10,627,090 |
| IBIT     | IBIT270115C00027000  |         3,514 |        513,044 | IBIT270115P00025000  |      202,061 |     9,698,928 |
| IBIT     | IBIT270129C00029000  |         3,583 |        383,381 | IBIT270115P00045000  |        3,810 |     6,743,700 |
| IBIT     | IBIT270115C00027500  |         2,754 |        327,726 | IBIT270115P00046000  |        3,480 |     6,507,600 |
| INTC     | INTC270219C00057500  |        16,502 |      9,505,152 | INTC270115P00100000  |       29,115 |   126,067,950 |
| INTC     | INTC270219C00060000  |         2,480 |      1,165,600 | INTC270115P00105000  |       24,896 |   120,372,160 |
| INTC     | INTC261231C00057000  |        15,692 |        894,444 | INTC270115P00110000  |       14,935 |    79,752,900 |
| INTC     | INTC270115C00060000  |         5,118 |        885,414 | INTC270115P00085000  |       17,985 |    51,077,400 |
| IONQ     | IONQ270108C00033000  |         4,614 |      1,038,150 | IONQ261231P00034000  |        1,672 |       125,400 |
| IONQ     | IONQ261231C00033000  |         5,571 |        735,372 | IONQ270108P00033000  |          995 |       117,410 |
| IONQ     | IONQ270108C00034000  |         2,545 |        447,920 | IONQ270219P00030000  |          471 |       106,446 |
| IONQ     | IONQ261231C00035000  |        11,126 |        400,536 | IONQ270219P00035000  |          223 |       105,925 |
| IREN     | IREN270219C00015000  |         4,927 |        817,882 | IREN270115P00037000  |        3,084 |     7,373,844 |
| IREN     | IREN270115C00014000  |         7,122 |        598,248 | IREN270115P00032000  |        2,495 |     4,710,560 |
| IREN     | IREN270115C00013500  |         3,951 |        406,953 | IREN270115P00040000  |        1,099 |     2,950,815 |
| IREN     | IREN270115C00015000  |         4,533 |        253,848 | IREN270115P00035000  |        1,057 |     2,325,400 |
| MARA     | MARA270108C00004500  |         6,896 |        165,504 | MARA261231P00008000  |        1,255 |       444,270 |
| MARA     | MARA261231C00004500  |         8,216 |         65,728 | MARA270115P00007000  |        1,104 |       280,416 |
| MRVL     | MRVL270115C00120000  |           426 |      1,650,750 | MRVL270115P00280000  |        1,950 |    23,770,500 |
| MRVL     | MRVL270122C00120000  |           400 |      1,648,000 | MRVL270115P00260000  |        1,950 |    19,860,750 |
| MRVL     | MRVL270115C00145000  |           416 |        698,048 | MRVL270115P00250000  |        1,350 |    12,399,750 |
| MRVL     | MRVL270108C00150000  |           417 |        470,376 | MRVL270115P00230000  |          825 |     5,919,375 |
| MSTR     | MSTR270108C00065000  |        20,284 |      4,949,296 | MSTR270115P00150000  |        6,353 |    55,779,340 |
| MSTR     | MSTR270108C00066000  |         8,270 |      1,711,890 | MSTR270115P00140000  |        3,304 |    25,721,640 |
| MSTR     | MSTR270108C00069000  |        13,352 |      1,602,240 | MSTR270115P00170000  |        1,371 |    14,779,380 |
| MSTR     | MSTR261231C00061000  |         6,736 |      1,448,240 | MSTR270115P00120000  |        1,350 |     7,789,500 |
| NET      | NET270115C00400000   |         1,094 |      3,253,556 | NET270219P00320000   |        2,019 |     1,766,625 |
| NET      | NET270219C00250000   |           153 |      2,584,935 | NET270219P00300000   |        2,060 |     1,174,200 |
| NET      | NET270219C00260000   |           155 |      2,493,175 | NET270219P00570000   |           75 |     1,140,750 |
| NET      | NET270115C00450000   |         2,388 |      1,946,220 | NET270108P00410000   |          926 |     1,018,600 |
| NFLX     | NFLX270115C00041000  |        30,245 |     65,782,875 | NFLX270115P00090000  |        2,580 |     7,120,800 |
| NFLX     | NFLX270115C00040000  |        15,122 |     34,704,990 | NFLX270115P00140000  |          550 |     4,276,250 |
| NFLX     | NFLX270115C00042000  |        15,128 |     31,012,400 | NFLX270115P00072000  |        3,960 |     3,663,000 |
| NFLX     | NFLX270115C00063000  |         3,199 |        470,253 | NFLX270115P00085000  |        1,210 |     2,746,700 |
| NVDA     | NVDA270219C00150000  |        19,946 |     10,371,920 | NVDA270115P00190000  |       81,992 |   439,477,120 |
| NVDA     | NVDA261230C00136000  |       114,599 |      7,219,737 | NVDA270115P00200000  |       56,613 |   360,398,358 |
| NVDA     | NVDA261231C00137000  |        60,639 |      7,034,124 | NVDA270115P00195000  |       25,059 |   147,346,920 |
| NVDA     | NVDA270115C00140000  |        14,487 |      6,446,715 | NVDA270115P00185000  |       28,227 |   136,167,048 |
| OKLO     | OKLO270115C00021000  |           774 |         58,824 | OKLO270115P00075000  |          860 |     4,785,040 |
| OKLO     | OKLO261231C00019000  |           493 |         31,059 | OKLO270115P00035000  |          523 |       823,725 |
| OKLO     | OKLO270219C00020000  |           137 |         29,318 | OKLO270115P00032000  |          360 |       450,360 |
| QCOM     | QCOM270115C00160000  |           217 |        154,070 | QCOM270115P00210000  |          300 |     1,492,500 |
| QCOM     | QCOM270115C00155000  |           143 |        144,573 | QCOM270115P00200000  |          300 |     1,192,500 |
| QQQ      | QQQ261230C00667000   |       145,083 |     36,851,082 | QQQ261230P00676000   |      138,970 |    91,859,170 |
| QQQ      | QQQ261230C00668000   |       209,892 |     29,384,880 | QQQ261230P00675000   |      162,264 |    90,867,840 |
| QQQ      | QQQ261230C00666000   |        59,390 |     20,489,550 | QQQ261230P00677000   |       74,435 |    56,421,730 |
| QQQ      | QQQ270129C00695000   |        39,312 |     19,813,248 | QQQ261230P00674000   |      125,858 |    56,258,526 |
| RIOT     | RIOT270115C00019000  |        25,035 |      1,101,540 | RIOT270115P00017500  |        5,114 |       756,872 |
| RIOT     | RIOT270115C00021000  |        60,188 |        963,008 | RIOT261231P00018000  |        4,923 |       477,531 |
| RIOT     | RIOT270115C00022000  |        48,235 |        385,880 | RIOT270108P00018000  |        1,395 |       192,510 |
| RKLB     | RKLB270129C00055000  |         1,007 |        347,415 | RKLB270115P00165000  |        2,600 |    29,237,000 |
| RKLB     | RKLB270115C00055000  |           463 |        115,750 | RKLB270115P00210000  |          891 |    13,975,335 |
| RKLB     | RKLB270219C00060000  |           260 |         96,200 | RKLB270115P00130000  |          270 |     2,080,350 |
| RKLB     | RKLB270219C00055000  |           173 |         88,230 | RKLB270115P00090000  |          290 |     1,090,400 |
| SLV      | SLV270219C00025000   |           330 |        386,100 | SLV270115P00095000   |        9,000 |    52,830,000 |
| SLV      | SLV270129C00041000   |         6,049 |        326,646 | SLV270115P00055000   |       27,827 |    51,062,545 |
| SLV      | SLV270219C00030000   |           394 |        277,770 | SLV270115P00050000   |       35,890 |    48,630,950 |
| SLV      | SLV261230C00027000   |           261 |        243,513 | SLV270115P00070000   |        5,759 |    19,321,445 |
| SMCI     | SMCI270115C00030000  |         6,705 |        254,790 | SMCI270219P00033000  |          235 |       185,180 |
| SMH      | SMH270219C00450000   |           526 |      1,267,660 | SMH270115P00580000   |        8,280 |   118,404,000 |
| SMH      | SMH270115C00450000   |           468 |        491,400 | SMH270115P00550000   |        3,870 |    43,731,000 |
| SMH      | SMH270219C00440000   |           156 |        444,600 | SMH270115P00595000   |        2,365 |    37,757,225 |
| SMH      | SMH261231C00450000   |         4,981 |        328,746 | SMH270115P00525000   |        3,015 |    26,456,625 |
| SNDK     | SNDK270219C00090000  |         9,373 |      9,373,000 | SNDK270115P00168750  |       21,680 |   181,461,600 |
| SNDK     | SNDK270115C00065000  |           500 |      1,079,000 | SNDK270115P00206250  |       12,815 |   154,805,200 |
| SNDK     | SNDK270108C00090000  |         3,850 |      1,043,350 | SNDK270115P00175000  |        8,766 |    78,981,660 |
| SNDK     | SNDK270205C00090000  |         1,186 |      1,008,100 | SNDK270115P00151250  |        6,055 |    41,355,650 |
| SPCX     | SPCX261230C00150000  |        92,336 |      9,233,600 | SPCX270115P00200000  |        8,808 |    44,436,360 |
| SPCX     | SPCX261231C00150000  |        28,980 |      6,288,660 | SPCX270115P00185000  |        3,795 |    13,680,975 |
| SPCX     | SPCX270115C00145000  |         5,182 |      4,819,260 | SPCX261231P00170000  |        3,452 |     6,558,800 |
| SPCX     | SPCX261230C00149000  |        21,818 |      4,472,690 | SPCX270115P00190000  |          901 |     3,680,585 |
| SPY      | SPY261230C00728000   |       239,098 |     43,276,738 | SPY261230P00735000   |      379,696 |   195,923,136 |
| SPY      | SPY261230C00729000   |       358,208 |     27,940,224 | SPY261230P00736000   |      317,200 |   195,395,200 |
| SPY      | SPY261230C00727000   |        90,683 |     25,572,606 | SPY261230P00734000   |      322,228 |   136,946,900 |
| SPY      | SPY261231C00730000   |        75,443 |     18,936,193 | SPY261230P00733000   |      405,681 |   129,817,920 |
| TLT      | TLT270108C00080000   |        20,906 |        459,932 | TLT270115P00090000   |        4,474 |     4,831,920 |
| TLT      | TLT270219C00079000   |         2,103 |        317,553 | TLT270115P00087000   |        3,900 |     3,042,000 |
| TLT      | TLT270219C00080000   |         2,729 |        283,816 | TLT270115P00085000   |        4,656 |     2,677,200 |
| TLT      | TLT270115C00080000   |         5,468 |        235,124 | TLT270115P00095000   |        1,200 |     1,890,000 |
| TSLA     | TSLA261230C00385000  |       152,588 |     39,062,528 | TSLA270115P00500000  |          540 |     6,180,300 |
| TSLA     | TSLA261230C00382500  |        23,939 |     11,897,683 | TSLA270219P00490000  |          500 |     5,336,000 |
| TSLA     | TSLA261231C00385000  |        17,254 |      8,195,650 | TSLA261231P00385000  |       19,011 |     4,220,442 |
| TSLA     | TSLA270115C00400000  |         9,195 |      7,585,875 | TSLA261230P00390000  |       14,716 |     3,649,568 |
| TSM      | TSM270219C00350000   |           463 |        833,400 | TSM270115P00460000   |        2,650 |    31,588,000 |
| TSM      | TSM270219C00360000   |           497 |        705,740 | TSM270115P00450000   |        2,505 |    27,354,600 |
| TSM      | TSM270115C00350000   |           593 |        560,385 | TSM270115P00500000   |        1,203 |    19,145,745 |
| TSM      | TSM270219C00340000   |           201 |        461,697 | TSM270115P00470000   |          400 |     5,168,000 |
| UNH      | UNH270219C00370000   |         1,372 |      1,564,080 | UNH270219P00350000   |          666 |     1,196,802 |
| UNH      | UNH270115C00370000   |         3,124 |      1,468,280 | UNH261231P00500000   |           34 |       505,036 |
| UNH      | UNH270219C00350000   |           132 |        265,320 | UNH270115P00380000   |          116 |       367,140 |
| UNH      | UNH270219C00380000   |           309 |        257,088 | UNH270108P00347500   |          736 |       312,800 |
| WULF     | WULF270115C00010000  |         3,763 |        252,121 | WULF270115P00011000  |       10,142 |     1,572,010 |
| WULF     | WULF270129C00002000  |           197 |        157,009 | WULF261231P00011000  |       10,193 |     1,202,774 |
| XLF      | XLF270115C00043000   |           146 |        187,318 | XLF261231P00056500   |       16,491 |     1,533,663 |
| XLF      | XLF270108C00054500   |           488 |         64,416 | XLF270219P00055000   |        4,669 |       457,562 |
| XLF      | XLF270115C00056000   |         1,129 |         57,579 | XLF270115P00055000   |        8,247 |       420,597 |
| ^VIX     | VIX270120C00018500   |        48,232 |      6,366,624 | VIX270120P00023000   |       20,058 |    10,169,406 |
| ^VIX     | VIX270217C00022000   |        29,210 |      4,410,710 | VIX270120P00019500   |       40,002 |     8,400,420 |
| ^VIX     | VIX270217C00035000   |        69,748 |      4,324,376 | VIX270120P00020000   |       15,604 |     3,916,604 |
| ^VIX     | VIX270120C00017000   |        16,464 |      3,111,696 | VIX270120P00018500   |       25,609 |     3,431,606 |

## T3 — Top 3 OTM Premiums per Ticker (rows ≥ $250,000)

| Ticker   | Call Contract        |   Call Volume |   Call Premium | Put Contract         |   Put Volume |   Put Premium |
|:---------|:---------------------|--------------:|---------------:|:---------------------|-------------:|--------------:|
| AAPL     | AAPL270115C00340000  |         4,280 |      2,824,800 | AAPL270115P00330000  |        5,323 |     1,399,949 |
| AAPL     | AAPL261231C00340000  |        11,590 |      1,958,710 | AAPL261231P00337500  |       14,701 |       764,452 |
| AAPL     | AAPL261230C00340000  |        70,995 |      1,774,875 | AAPL270219P00300000  |        2,658 |       722,976 |
| AMZN     | AMZN270108C00275000  |         5,506 |      1,899,570 | AMZN270219P00235000  |        5,841 |     2,015,145 |
| AMZN     | AMZN270115C00275000  |         3,055 |      1,671,085 | AMZN270122P00270000  |        1,488 |       979,104 |
| AMZN     | AMZN270115C00280000  |         4,413 |      1,509,246 | AMZN270115P00270000  |        1,742 |       958,100 |
| ANT      | ANT261231C00155000   |        63,213 |     10,746,210 | ANT261231P00150000   |       78,846 |     8,278,830 |
| ANT      | ANT270108C00160000   |        16,424 |      6,569,600 | ANT270115P00150000   |        8,291 |     6,019,266 |
| ANT      | ANT270108C00155000   |         8,870 |      5,322,000 | ANT270108P00150000   |       11,970 |     5,925,150 |
| ARM      | ARM270108C00180000   |         1,984 |      1,111,040 | ARM270108P00175000   |          566 |       399,030 |
| ARM      | ARM270108C00185000   |         1,972 |        719,780 | ARM270115P00170000   |          460 |       332,120 |
| ARM      | ARM270115C00190000   |           271 |        130,080 | ARM270115P00172500   |          295 |       250,160 |
| AVGO     | AVGO270219C00400000  |         1,683 |      3,988,710 | AVGO270219P00380000  |          993 |     1,762,575 |
| AVGO     | AVGO270115C00400000  |         1,451 |      1,625,120 | AVGO270219P00390000  |          776 |     1,718,840 |
| AVGO     | AVGO261231C00395000  |         3,415 |      1,024,500 | AVGO270115P00390000  |        1,328 |     1,540,480 |
| BABA     | BABA270219C00090000  |           583 |        152,746 | BABA270219P00075000  |        2,225 |       540,675 |
| CIFR     | CIFR270219C00008000  |         5,185 |        295,545 | CIFR270115P00006000  |          760 |        27,360 |
| COIN     | COIN270108C00096000  |         9,088 |      2,590,080 | COIN270115P00092500  |        1,075 |       559,000 |
| COIN     | COIN270108C00100000  |         8,984 |      1,482,360 | COIN270129P00090000  |          781 |       474,067 |
| COIN     | COIN270115C00100000  |         2,507 |        742,072 | COIN270108P00090000  |        1,219 |       301,093 |
| CRWD     | CRWD270115C00275000  |         2,857 |      3,414,115 | CRWD270219P00250000  |          999 |     1,263,735 |
| CRWD     | CRWD270108C00280000  |         2,817 |      1,774,710 | CRWD261231P00270000  |        3,520 |       880,000 |
| CRWD     | CRWD270219C00280000  |           813 |      1,666,650 | CRWD270219P00270000  |          389 |       822,735 |
| CRWV     | CRWV270219C00065000  |         1,542 |        508,860 | CRWV270108P00050000  |        6,804 |       904,932 |
| CRWV     | CRWV270219C00060000  |           560 |        266,000 | CRWV270115P00053000  |        1,781 |       637,598 |
| CRWV     | CRWV270108C00055000  |         1,073 |        246,790 | CRWV270115P00050000  |        2,381 |       559,535 |
| GLD      | GLD270115C00330000   |         3,483 |      1,375,785 | GLD270219P00320000   |          970 |       976,790 |
| GLD      | GLD270219C00340000   |           752 |        450,448 | GLD270115P00310000   |        3,175 |       742,950 |
| GLD      | GLD270115C00335000   |         1,541 |        400,660 | GLD261231P00320000   |        5,657 |       435,589 |
| GOOG     | GOOG270219C00280000  |           392 |        648,760 | GOOG270219P00275000  |        2,426 |     3,360,010 |
| GOOG     | GOOG270115C00300000  |         3,771 |        490,230 | GOOG270219P00245000  |        1,137 |       494,595 |
| GOOG     | GOOG270108C00280000  |           864 |        432,000 | GOOG270129P00275000  |          591 |       490,530 |
| GOOGL    | GOOGL270219C00310000 |        46,031 |     31,899,483 | GOOGL270219P00275000 |        1,332 |     1,708,956 |
| GOOGL    | GOOGL270219C00320000 |        45,731 |     21,950,880 | GOOGL270115P00280000 |        2,546 |     1,667,630 |
| GOOGL    | GOOGL270219C00285000 |         2,152 |      3,486,240 | GOOGL270115P00275000 |        2,017 |       937,905 |
| IBIT     | IBIT270115C00030000  |        22,234 |        800,424 | IBIT270115P00025000  |      202,061 |     9,698,928 |
| IBIT     | IBIT270129C00029000  |         3,583 |        383,381 | IBIT270115P00023000  |      206,361 |     4,333,581 |
| IBIT     | IBIT270115C00027500  |         2,754 |        327,726 | IBIT270115P00027000  |        3,477 |       375,516 |
| INTC     | INTC270219C00057500  |        16,502 |      9,505,152 | INTC270219P00045000  |        6,903 |     1,083,771 |
| INTC     | INTC270219C00060000  |         2,480 |      1,165,600 | INTC270115P00050000  |        5,493 |       428,454 |
| INTC     | INTC261231C00057000  |        15,692 |        894,444 | INTC270219P00052500  |        1,093 |       410,968 |
| IONQ     | IONQ270108C00034000  |         2,545 |        447,920 | IONQ270108P00033000  |          995 |       117,410 |
| IONQ     | IONQ261231C00035000  |        11,126 |        400,536 | IONQ270219P00030000  |          471 |       106,446 |
| IONQ     | IONQ261231C00034000  |         4,942 |        360,766 | IONQ261231P00033000  |        3,097 |       102,201 |
| IREN     | IREN270219C00015000  |         4,927 |        817,882 | IREN270219P00010000  |        2,242 |       206,264 |
| IREN     | IREN270115C00014000  |         7,122 |        598,248 | IREN270115P00012500  |        2,112 |       190,080 |
| IREN     | IREN270115C00013500  |         3,951 |        406,953 | IREN261231P00013000  |        6,335 |       177,380 |
| MRVL     | MRVL270219C00170000  |           424 |        470,216 | MRVL270129P00155000  |          540 |       585,900 |
| MRVL     | MRVL261231C00160000  |         2,985 |        426,855 | MRVL270115P00150000  |          976 |       522,160 |
| MRVL     | MRVL270108C00160000  |           591 |        336,870 | MRVL270108P00155000  |          475 |       241,300 |
| MSTR     | MSTR270108C00065000  |        20,284 |      4,949,296 | MSTR270108P00060000  |        5,006 |     1,171,404 |
| MSTR     | MSTR270108C00066000  |         8,270 |      1,711,890 | MSTR270108P00056500  |        2,992 |       400,928 |
| MSTR     | MSTR270108C00069000  |        13,352 |      1,602,240 | MSTR270115P00055000  |        2,068 |       390,852 |
| NET      | NET270115C00450000   |         2,388 |      1,946,220 | NET270219P00320000   |        2,019 |     1,766,625 |
| NET      | NET270219C00460000   |           665 |      1,812,125 | NET270219P00300000   |        2,060 |     1,174,200 |
| NET      | NET270219C00500000   |           871 |      1,471,990 | NET270108P00410000   |          926 |     1,018,600 |
| NFLX     | NFLX270115C00063000  |         3,199 |        470,253 | NFLX270115P00060000  |        3,230 |       264,860 |
| NFLX     | NFLX270115C00065000  |         6,087 |        462,612 | NFLX261231P00062000  |        9,603 |       249,678 |
| NFLX     | NFLX270122C00063000  |         1,281 |        416,325 | NFLX270219P00060000  |          793 |       237,900 |
| NVDA     | NVDA270219C00150000  |        19,946 |     10,371,920 | NVDA270219P00120000  |       12,554 |     4,757,966 |
| NVDA     | NVDA261231C00137000  |        60,639 |      7,034,124 | NVDA261231P00136000  |       33,850 |     3,486,550 |
| NVDA     | NVDA270115C00140000  |        14,487 |      6,446,715 | NVDA270219P00130000  |        4,460 |     3,064,020 |
| QQQ      | QQQ270129C00695000   |        39,312 |     19,813,248 | QQQ270129P00655000   |       25,631 |    24,451,974 |
| QQQ      | QQQ261231C00670000   |        61,144 |     17,120,320 | QQQ261231P00669000   |       34,277 |     8,912,020 |
| QQQ      | QQQ270115C00670000   |         7,720 |      8,831,680 | QQQ261231P00668000   |       34,200 |     7,660,800 |
| RIOT     | RIOT270115C00019000  |        25,035 |      1,101,540 | RIOT270115P00016000  |          782 |        55,522 |
| RIOT     | RIOT270115C00021000  |        60,188 |        963,008 | RIOT270219P00014000  |          697 |        54,366 |
| RIOT     | RIOT270115C00022000  |        48,235 |        385,880 | RIOT270115P00016500  |          373 |        35,435 |
| RKLB     | RKLB270129C00055000  |         1,007 |        347,415 | RKLB270219P00045000  |        1,002 |       218,436 |
| SLV      | SLV270129C00041000   |         6,049 |        326,646 | SLV270106P00036000   |        4,573 |       274,380 |
| SLV      | SLV270219C00040000   |         1,940 |        232,800 | SLV270115P00036000   |        2,250 |       258,750 |
| SMCI     | SMCI270115C00030000  |         6,705 |        254,790 | SMCI270219P00022000  |          645 |        91,590 |
| SMH      | SMH270219C00450000   |           526 |      1,267,660 | SMH270115P00420000   |        2,119 |     1,794,793 |
| SMH      | SMH270115C00450000   |           468 |        491,400 | SMH270115P00435000   |          554 |       768,398 |
| SMH      | SMH270219C00440000   |           156 |        444,600 | SMH270115P00430000   |          602 |       731,430 |
| SNDK     | SNDK270219C00090000  |         9,373 |      9,373,000 | SNDK270108P00085000  |        2,277 |       933,570 |
| SNDK     | SNDK270108C00090000  |         3,850 |      1,043,350 | SNDK270129P00080000  |        1,414 |       848,400 |
| SNDK     | SNDK270205C00090000  |         1,186 |      1,008,100 | SNDK261231P00085000  |        4,822 |       583,462 |
| SPCX     | SPCX261231C00152500  |        46,530 |      4,094,640 | SPCX270108P00150000  |        6,644 |     2,192,520 |
| SPCX     | SPCX270122C00155000  |         6,411 |      3,032,403 | SPCX261231P00150000  |       18,361 |     1,927,905 |
| SPCX     | SPCX270115C00155000  |         7,008 |      2,578,944 | SPCX270115P00150000  |        3,642 |     1,711,740 |
| SPY      | SPY261231C00730000   |        75,443 |     18,936,193 | SPY270219P00670000   |       49,822 |    17,138,768 |
| SPY      | SPY261231C00731000   |        39,983 |      7,956,617 | SPY270219P00675000   |       36,237 |    13,987,482 |
| SPY      | SPY261231C00732000   |        51,096 |      7,868,784 | SPY261231P00729000   |       59,201 |    11,425,793 |
| TLT      | TLT270108C00080000   |        20,906 |        459,932 | TLT270106P00079000   |       11,207 |       302,589 |
| TLT      | TLT270219C00080000   |         2,729 |        283,816 | TLT270219P00077000   |        5,364 |       241,380 |
| TSLA     | TSLA270115C00400000  |         9,195 |      7,585,875 | TSLA261231P00385000  |       19,011 |     4,220,442 |
| TSLA     | TSLA261231C00390000  |        30,019 |      6,784,294 | TSLA261231P00387500  |        9,950 |     3,134,250 |
| TSLA     | TSLA270219C00390000  |           946 |      2,460,546 | TSLA261230P00387500  |       49,631 |     1,935,609 |
| TSM      | TSM270219C00350000   |           463 |        833,400 | TSM270115P00332500   |          790 |       669,130 |
| TSM      | TSM270219C00360000   |           497 |        705,740 | TSM270115P00340000   |          480 |       554,400 |
| TSM      | TSM270115C00350000   |           593 |        560,385 | TSM270219P00340000   |          271 |       509,480 |
| UNH      | UNH270219C00370000   |         1,372 |      1,564,080 | UNH270108P00347500   |          736 |       312,800 |
| UNH      | UNH270115C00370000   |         3,124 |      1,468,280 | UNH270115P00345000   |           84 |        78,960 |
| UNH      | UNH270219C00350000   |           132 |        265,320 | UNH270219P00330000   |           78 |        78,780 |
| WULF     | WULF270115C00010000  |         3,763 |        252,121 | WULF270219P00009000  |        2,649 |       243,708 |
| XLF      | XLF270115C00056000   |         1,129 |         57,579 | XLF270219P00055000   |        4,669 |       457,562 |
| XLF      | XLF270219C00057000   |           690 |         51,750 | XLF270115P00055000   |        8,247 |       420,597 |
| ^VIX     | VIX270120C00018500   |        48,232 |      6,366,624 | VIX270120P00016500   |        9,661 |       280,169 |
| ^VIX     | VIX270217C00022000   |        29,210 |      4,410,710 | VIX270217P00016500   |        3,036 |       151,800 |
| ^VIX     | VIX270217C00035000   |        69,748 |      4,324,376 | VIX270120P00016000   |        4,762 |        76,192 |

*premium = volume × lastPrice × 100 · OTM = calls strike>spot, puts strike<spot · T4 uses the cleaned chain: ≥2 DTE, OTM only, leveraged ETFs folded into their underlying, ^VIX ratio inverted · Net Signed Premium = bought calls/sold puts minus sold calls/bought puts, side from lastPrice vs bid/ask (prints outside the closing quote are not signed) · generated by options-flow-pipeline*

---

**Data quality:** requested: 56 · fetched: 56 · failed: 0 · gated: 10 · coverage: 70% quoted · 89% OI · stale volume: 17,489 contracts (19% of premium) dropped · run: scheduled 17:23 ET 12-30 · started 17:53 ET 12-30 (+30m)

_Signal check (full history, 2026-06-18 to 2026-12-22, single stocks): IC = average nightly rank correlation between a score and the following move. The interval is a block bootstrap over the overlapping windows; "separate windows" counts non-overlapping ones, the real sample size. A score whose IC flips sign between rising and falling baskets (both sides ±0.03 or more) is tracking market exposure. Describes the past; not a price forecast._

| Score                     | Horizon     | IC    | 95% interval   | Separate windows   | Rising baskets   | Falling baskets   | Sign flips            |
|:--------------------------|:------------|:------|:---------------|:-------------------|:-----------------|:------------------|:----------------------|
| Composite (strength rank) | 5 sessions  | -0.02 | -0.10 to +0.05 | 25                 | -0.05            | -0.01             | no                    |
| Trend                     | 5 sessions  | +0.00 | -0.09 to +0.10 | 25                 | -0.02            | +0.01             | no                    |
| Flow                      | 5 sessions  | -0.01 | -0.07 to +0.04 | 25                 | -0.06            | +0.02             | no                    |
| Rank v2 (shadow)          | 5 sessions  | +0.06 | -0.00 to +0.13 | 23                 | +0.07            | +0.06             | no                    |
| Composite (strength rank) | 10 sessions | +0.00 | -0.07 to +0.09 | 12                 | +0.02            | -0.01             | no                    |
| Trend                     | 10 sessions | +0.01 | -0.11 to +0.15 | 12                 | +0.08            | -0.02             | no                    |
| Flow                      | 10 sessions | +0.02 | -0.06 to +0.09 | 12                 | -0.04            | +0.05             | yes (market exposure) |
| Rank v2 (shadow)          | 10 sessions | +0.07 | -0.02 to +0.16 | 11                 | +0.14            | +0.03             | no                    |

_Rank v2 was designed on this same history, so its row above is in-sample. Out of sample (sessions after 2026-12-22, 5-session IC): none resolved yet; the promotion rule needs 30+ with a positive average._