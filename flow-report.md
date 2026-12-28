# Options Flow Report (v1.3) — 2026-12-28

**Run stats:** 56/56 tickers fetched · 0 failed · 48,299 contracts

> Changes (12-23): backtest records redone without 08-27 (a bad snapshot: 4% of contracts quoted); stretched up now 660 flags at -1.5%, hedging unwinding 205 at +1.7%.  
> Changes (12-23): the scoreboard is now the strength rank: it describes current trend and flow and has not predicted returns so far. It shows each name's expected 5-day move (size, not direction); the report adds a shadow rank v2 and a signal check. The rank itself and the rank movers are unchanged.  
> Changes (12-28): stretched up split into quiet and busy rally.

## Market Regime

**neutral risk · contango (VIX/VIX3M=0.85, DoD +0.05) · positive gamma (moves dampened) · elevated vol · choppy/rangebound — momentum de-emphasised**

`Vol: ELEVATED · Trend: CHOP · Risk: NEUTRAL · Gamma: POSITIVE · SPY GEX: $9,562M`

_Risk inputs (ratio vs its 20-day average): XLY/XLP above, HYG/LQD above, SMH/SPY below, IWM/SPY below, SPY/TLT above (3 of 5 above; 4+ = risk-on, 1 or fewer = risk-off; the headline label changes after 2 nights in a row)._

_1-day moves: SPY -0.2% · QQQ -0.3%._

_Pipeline knobs: mom×0.60 · conviction≥0.80_

_Expected range next session: SPY ±0.6% · QQQ ±0.9% (0.8 × ATM IV × √(1/252); size, not direction)._

## Strength rank (all tickers by composite)

_Describes current trend and flow. It has not predicted returns so far._

_ΔRank vs 2026-12-24 (last clean session; bad or degraded nights are never a baseline)._

| Rank (of 50)   | Ticker   | Composite   | Trend%   | Mom%   | Flow%   | Rot%   | Conviction   | ΔRank   | Exp. 5d move   |
|:---------------|:---------|:------------|:---------|:-------|:--------|:-------|:-------------|:--------|:---------------|
| 1              | XLU      | 80.8        | 78       | 68     | 82      | 84     | NEUTRAL      | +29     | —              |
| 2              | SPCX     | 79.4        | 73       | 69     | 83      | N/A    | NEUTRAL      | +27     | ±5%            |
| 3              | AVGO     | 76.5        | 94       | 74     | 66      | 97     | NEUTRAL      | +14     | ±4%            |
| 4              | TSLA     | 73.9        | 62       | 52     | 81      | 68     | NEUTRAL      | +7      | ±5%            |
| 5              | RIOT     | 70.7        | 61       | 57     | 77      | 59     | NEUTRAL      | +16     | —              |
| 6              | AI       | 69.5        | 19       | 26     | 100     | 15     | CONFLICT     | -2      | —              |
| 7              | NET      | 65.6        | 100      | 96     | 45      | 98     | NEUTRAL      | +1      | ±7%            |
| 8              | AAPL     | 64.5        | 92       | 82     | 48      | 89     | NEUTRAL      | +11     | ±2%            |
| 9              | EOSE     | 63.6        | 9        | 12     | 96      | 11     | CONFLICT     | +13     | —              |
| 10             | MARA     | 62.2        | 16       | 17     | 90      | 10     | CONFLICT     | +4      | —              |
| 11             | MRVL     | 62.1        | 69       | 60     | 58      | 69     | NEUTRAL      | +24     | ±7%            |
| 12             | SNDK     | 61.8        | 58       | 57     | 64      | 53     | NEUTRAL      | -3      | ±9%            |
| 13             | WULF     | 60.5        | 30       | 33     | 79      | 32     | CONFLICT     | +5      | ±10%           |
| 14             | AMZN     | 60.4        | 89       | 72     | 43      | 97     | NEUTRAL      | -12     | ±3%            |
| 15             | OPEN     | 60.0        | 3        | 3      | 94      | 6      | CONFLICT     | -5      | —              |
| 16             | RGTI     | 58.4        | 22       | 24     | 80      | 24     | CONFLICT     | -4      | —              |
| 17             | INTC     | 57.4        | 38       | 52     | 69      | 35     | NEUTRAL      | +15     | ±8%            |
| 18             | MSTR     | 56.4        | 23       | 34     | 76      | 15     | CONFLICT     | -3      | ±10%           |
| 19             | SPY      | 55.9        | 84       | 77     | 39      | 78     | NEUTRAL      | +9      | ±1%            |
| 20             | NFLX     | 54.7        | 45       | 50     | 60      | 45     | NEUTRAL      | +14     | ±6%            |
| 21             | CIFR     | 53.0        | 12       | 16     | 77      | 8      | CONFLICT     | -5      | —              |
| 22             | TSM      | 52.4        | 59       | 61     | 48      | 48     | NEUTRAL      | +16     | ±4%            |
| 23             | NVDA     | 51.2        | 36       | 47     | 60      | 32     | NEUTRAL      | +8      | ±5%            |
| 24             | IREN     | 50.8        | 5        | 13     | 79      | 3      | CONFLICT     | +13     | ±11%           |
| 25             | QBTS     | 50.6        | 14       | 8      | 73      | 16     | CONFLICT     | +23     | —              |
| 26             | GOOG     | 50.6        | 39       | 41     | 57      | 47     | NEUTRAL      | -21     | ±4%            |
| 27             | CRWD     | 49.6        | 91       | 78     | 25      | 90     | CONFLICT     | -1      | ±6%            |
| 28             | RKLB     | 49.1        | 28       | 27     | 62      | 37     | NEUTRAL      | +22     | ±8%            |
| 29             | SLV      | 48.5        | 25       | 24     | 63      | 28     | NEUTRAL      | +12     | ±5%            |
| 30             | XLF      | 47.5        | 80       | 69     | 28      | 83     | CONFLICT     | +14     | ±2%            |
| 31             | CRWV     | 45.6        | 33       | 39     | 53      | 32     | NEUTRAL      | +18     | ±9%            |
| 32             | QCOM     | 45.2        | 56       | 53     | 39      | 56     | NEUTRAL      | -31     | ±6%            |
| 33             | IONQ     | 44.3        | 27       | 29     | 55      | 33     | NEUTRAL      | +13     | —              |
| 34             | GLD      | 42.1        | 48       | 51     | 38      | 44     | NEUTRAL      | -10     | ±3%            |
| 35             | QQQ      | 41.7        | 67       | 64     | 26      | 65     | NEUTRAL      | -2      | ±2%            |
| 36             | TLT      | 37.2        | 52       | 43     | 29      | 63     | NEUTRAL      | -33     | ±1%            |
| 37             | ETHA     | 36.7        | 34       | 48     | 38      | 26     | NEUTRAL      | -10     | ±7%            |
| 38             | UNH      | 35.1        | 75       | 66     | 11      | 73     | CONFLICT     | +9      | ±4%            |
| 39             | SMH      | 34.5        | 50       | 56     | 25      | 49     | NEUTRAL      | +6      | ±5%            |
| 40             | GOOGL    | 33.9        | 44       | 43     | 28      | 49     | NEUTRAL      | -34     | ±4%            |
| 41             | ARM      | 33.6        | 55       | 60     | 21      | 47     | NEUTRAL      | -1      | ±8%            |
| 42             | SMCI     | 33.0        | 42       | 51     | 27      | 38     | NEUTRAL      | -29     | ±8%            |
| 43             | COIN     | 29.7        | 20       | 28     | 35      | 19     | NEUTRAL      | -7      | ±8%            |
| 44             | BABA     | 28.7        | 41       | 49     | 22      | 39     | NEUTRAL      | -1      | ±5%            |
| 45             | IBIT     | 27.9        | 31       | 43     | 26      | 26     | NEUTRAL      | -3      | ±6%            |
| 46             | SMR      | 20.2        | 2        | 3      | 31      | 1      | NEUTRAL      | -7      | —              |
| 47             | HIMS     | 16.5        | 8        | 11     | 22      | 13     | NEUTRAL      | -22     | ±8%            |
| 48             | OKLO     | 13.7        | 6        | 8      | 18      | 12     | NEUTRAL      | -25     | —              |
| 49             | HIVE     | 7.7         | 17       | 20     | 2       | 22     | NEUTRAL      | -42     | —              |
| 50             | CLSK     | 6.6         | 11       | 15     | 4       | 8      | NEUTRAL      | -30     | —              |
| —              | XLV      | 68.2†       | 98       | 85     | N/A     | 91     | NEUTRAL      | ·       | —              |
| —              | XLE      | 67.6†       | 97       | 89     | N/A     | 86     | NEUTRAL      | ·       | —              |
| —              | XLP      | 67.0†       | 95       | 84     | N/A     | 90     | NEUTRAL      | ·       | —              |
| —              | XLRE     | 64.1†       | 88       | 73     | N/A     | 89     | NEUTRAL      | ·       | —              |
| —              | XLB      | 63.5†       | 86       | 84     | N/A     | 75     | NEUTRAL      | ·       | —              |
| —              | XLC      | 62.3†       | 83       | 71     | N/A     | 83     | NEUTRAL      | ·       | —              |
| —              | BIL      | 61.7†       | 81       | 82     | N/A     | 71     | NEUTRAL      | ·       | —              |
| —              | XLY      | 60.0†       | 77       | 65     | N/A     | 84     | NEUTRAL      | ·       | —              |
| —              | XLI      | 58.2†       | 72       | 63     | N/A     | 72     | NEUTRAL      | ·       | —              |
| —              | XLK      | 57.6†       | 70       | 68     | N/A     | 62     | NEUTRAL      | ·       | —              |
| —              | HYG      | 55.9†       | 66       | 62     | N/A     | 65     | NEUTRAL      | ·       | —              |
| —              | IWM      | 55.3†       | 64       | 59     | N/A     | 61     | NEUTRAL      | ·       | —              |
| —              | LQD      | 51.2†       | 53       | 41     | N/A     | 66     | NEUTRAL      | ·       | —              |
| —              | CPER     | 48.8†       | 47       | 49     | N/A     | 45     | NEUTRAL      | ·       | —              |
| —              | AAPX     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ANT      | N/A         | N/A      | N/A    | 69      | N/A    | INSUFFICIENT | ·       | ±8%            |
| —              | NVDU     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | NVDX     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | TSLL     | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^GSPC    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^SKEW    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^VIX     | N/A         | N/A      | N/A    | 8       | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^VIX3M   | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |
| —              | ^VVIX    | N/A         | N/A      | N/A    | N/A     | N/A    | INSUFFICIENT | ·       | —              |

_† no flow reading; flow counted as neutral in the composite, so the name is not ranked (—) and never a rank mover._

_Exp. 5d move: the typical size of a 5-session move priced by the options (0.8 × ATM IV × √(5/252)); size, not direction._

_Expected-move check (2026-12-24): actual 5-session moves averaged 0.87 of the one-sd implied move over the last 60 resolved sessions (fair 0.80; warn outside 0.65–0.95)._

## Sector Rotation / Relative Strength (top 15)

| Ticker   |   RS Rating |   Rel Str 63d | RS New-High   | Dual-Mom   |
|:---------|------------:|--------------:|:--------------|:-----------|
| CRWD     |          99 |           3.2 | No            | above cash |
| NET      |          97 |          14.5 | No            | above cash |
| AMZN     |          96 |          14.5 | No            | above cash |
| AVGO     |          94 |          19   | No            | above cash |
| AAPL     |          93 |           4.9 | No            | above cash |
| XLV      |          91 |           9.5 | No            | above cash |
| XLE      |          90 |           4.2 | No            | above cash |
| XLP      |          88 |          12.8 | No            | above cash |
| XLRE     |          86 |          13.5 | No            | above cash |
| MRVL     |          85 |         -32.5 | No            | above cash |
| XLF      |          83 |           6.9 | No            | below cash |
| XLC      |          82 |           8.8 | No            | below cash |
| XLY      |          80 |          12.2 | No            | below cash |
| UNH      |          78 |          -2.2 | No            | above cash |
| XLU      |          77 |          15.3 | No            | above cash |

## Option Skew — Extremes (top/bottom 8)

_Board-wide: protection demand falling across the board (typical name z -1.2 vs its own norm; of the 33 names with a fit tonight and 10+ prior sessions; 3 fitted with shorter history left out: 0 at z +1 or more, 19 at −1 or less). Hedging arrows are measured net of this move._

| Ticker   | Group    | Tilt             | Skew25 (vol pts)   | 90-110   | ATM IV %   | Skew/IV   | 1d Skew25   | 1d Skew/IV   | Hedging                       | z    | Flow        | Positioning   |
|:---------|:---------|:-----------------|:-------------------|:---------|:-----------|:----------|:------------|:-------------|:------------------------------|:-----|:------------|:--------------|
| SPY      | top 8    | put-skewed       | 4.1                | N/A      | 12.2       | 0.34      | +0.4        | +0.01        | steady → ~ (vol-level effect) | +0.5 | Neutral +3  |               |
| QQQ      | top 8    | put-skewed       | 5.0                | 11.3     | 17.7       | 0.28      | +0.4        | +0.01        | steady → ~ (vol-level effect) | +0.9 | Neutral +4  |               |
| XLF      | top 8    | put-skewed       | 4.1                | N/A      | 14.7       | 0.28      | -0.9        | +0.04        | n/a (short history)           |      | Neutral -19 |               |
| SMH      | top 8    | put-skewed       | 7.0                | 8.5      | 41.1       | 0.17      | +2.2        | +0.04        | hedging building ↑            | +1.5 | Bear -25    | defensive     |
| AAPL     | top 8    | put-skewed       | 3.1                | 8.1      | 22.1       | 0.14      | -0.3        | -0.03        | steady →                      | -0.2 | Neutral -9  |               |
| IBIT     | top 8    | put-skewed       | 7.7                | 7.5      | 57.2       | 0.13      | +0.1        | +0.01        | steady →                      | 0.0  | Neutral -6  |               |
| AVGO     | top 8    | put-skewed       | 4.4                | 5.2      | 39.9       | 0.11      | +1.5        | +0.03        | hedging building ↑            | +1.1 | Neutral -2  |               |
| AMZN     | top 8    | put-skewed       | 3.0                | 5.8      | 28.0       | 0.11      | -0.2        | -0.01        | steady →                      | +0.2 | Neutral +8  |               |
| HIMS     | bottom 8 | call-skewed      | -4.5               | -2.4     | 66.9       | -0.07     | -4.8        | -0.07        | steady →                      | -0.4 | Neutral -2  |               |
| TLT      | bottom 8 | call-skewed      | -0.5               | N/A      | 10.7       | -0.04     | +0.1        | +0.01        | hedging building ↑            | +1.3 | Neutral -2  |               |
| IREN     | bottom 8 | call-skewed      | -2.0               | -0.6     | 100.6      | -0.02     | -3.4        | -0.03        | steady →                      | -0.6 | Neutral +11 |               |
| BABA     | bottom 8 | call-skewed      | -0.8               | -0.9     | 41.2       | -0.02     | +0.6        | +0.02        | steady →                      | -0.1 | Neutral +2  |               |
| SLV      | bottom 8 | call-skewed      | -0.3               | 0.5      | 42.3       | -0.01     | +1.1        | +0.03        | steady → ~ (vol-level effect) | 0.0  | Neutral +6  |               |
| INTC     | bottom 8 | call-skewed      | -0.4               | 0.3      | 70.0       | -0.01     | -1.0        | -0.02        | steady →                      | -0.6 | Bull +41    |               |
| SNDK     | bottom 8 | least put-skewed | 0.0                | 0.9      | 83.3       | 0.00      | -2.4        | -0.03        | steady →                      | -0.4 | Neutral +9  |               |
| QCOM     | bottom 8 | least put-skewed | 0.1                | -1.4     | 50.2       | 0.00      | -1.0        | -0.02        | steady →                      | -0.8 | Neutral -5  |               |

_36 of 56 tickers had a fittable smile. Skew25 = how much more an out-of-the-money put costs than the matching out-of-the-money call, in vol points, at a constant 30-day tenor, re-derived from bid/ask mids (Yahoo's own IV field is not used). Positive = puts richer, the normal state — so read the *ranking*, not the level. Tilt is by sign: call-skewed = Skew/IV below 0; least put-skewed = 0 to 0.02; put-skewed above. Hedging = tonight's Skew/IV against the name's own previous 20 sessions (z = standard deviations from that average), net of the typical name's move tonight (the Board-wide line above): building when z is at least +1, easing at −1 or below, else steady (building also needs the 1d Skew25 change above zero); n/a until 10 prior sessions exist. It describes protection demand, not a price forecast. 1d = change since the name's previous session. A Hedging arrow marked ~ (vol-level effect) means Skew/IV and Skew25 moved in opposite directions: the ratio moved because ATM IV moved, not because put premium did._

## Mega-Cap Tech Skew

| Ticker   | Skew25 (vol pts)   | 90-110   | ATM IV %   | Skew/IV   | Rank     | Read           | Hedging            | z    | Flow       | Positioning   |
|:---------|:-------------------|:---------|:-----------|:----------|:---------|:---------------|:-------------------|:-----|:-----------|:--------------|
| NVDA     | 3.1                | 3.6      | 47.7       | 0.06      | 15 of 36 | put-skewed     | steady →           | +0.4 | Neutral +8 |               |
| AAPL     | 3.1                | 8.1      | 22.1       | 0.14      | 5 of 36  | steep put skew | steady →           | -0.2 | Neutral -9 |               |
| AMZN     | 3.0                | 5.8      | 28.0       | 0.11      | 8 of 36  | steep put skew | steady →           | +0.2 | Neutral +8 |               |
| GOOGL    | 2.4                | 3.9      | 31.3       | 0.08      | 11 of 36 | put-skewed     | steady →           | +0.6 | Neutral +4 |               |
| TSLA     | 3.4                | 4.5      | 42.6       | 0.08      | 10 of 36 | put-skewed     | steady →           | +0.2 | Neutral -8 |               |
| AVGO     | 4.4                | 5.2      | 39.9       | 0.11      | 7 of 36  | steep put skew | hedging building ↑ | +1.1 | Neutral -2 |               |

_Mega-cap tech: 6 of 6 fitted · median Skew/IV 0.09 vs 0.04 for the other names · richer downside protection than the rest of the board · steepest: AAPL, AMZN, AVGO._ _Steep put skew = put-skewed and in the top quarter of the board (rank 9 or better of 36)._

_Flow = premium-weighted flow score: 100 × (bought calls + sold puts − sold calls − bought puts) ÷ total out-of-the-money premium, sides estimated from the last trade against bid/ask (a last trade outside the closing quote is left unsigned); Bull at +20 or more, Bear at −20 or less. Positioning: defensive = hedging building with Bear flow; speculative = hedging easing with Bull flow; blank otherwise. Positioning describes what is being hedged and flowed tonight. It is not a price forecast._

## Stretch & Reversal Watch (experimental)

| Watch                      | Tonight                                                                                      | Flagged   | Backtest (before live)                                          | Live since 2026-11-06                                                             | Vs similar-vol names           |
|:---------------------------|:---------------------------------------------------------------------------------------------|:----------|:----------------------------------------------------------------|:----------------------------------------------------------------------------------|:-------------------------------|
| hedging unwinding          | none                                                                                         | 0 of 33   | 205 flags · +1.7% vs avg name · 60% beat it                     | 26 flags, 11 distinct · +2.4% vs avg name · 64% beat it                           | +1.3% before live · -1.3% live |
| quiet rally (experimental) | MSTR (+8%, z 0.5, sector-rel +1%, turnover 0.7×, not crowded, fade not yet active, 1d -3.5%) | 1 of 32   | in-sample: 179 distinct · -1.2% vs similar-vol (-2.4% to -0.1%) | none resolved yet (counts from 2026-12-28)                                        | test: 0 of 40 live flags       |
| busy rally (experimental)  | none                                                                                         | 0 of 32   | in-sample: 85 distinct · +0.5% vs similar-vol (-1.3% to +2.4%)  | none resolved yet (counts from 2026-12-28)                                        | no test set                    |
| washed out                 | none                                                                                         | 0 of 33   | 118 flags · -0.1% vs avg name · 57% beat it (no edge so far)    | 61 flags, 34 distinct · +3.1% vs avg name · 53% beat it                           | +0.2% before live · +2.4% live |
| puts closing               | CLSK (99% puts), COIN (97% puts), CRWV (97% puts), SPY (95% puts), CRWD (94% puts)           | 9 of 48   | 858 flags · +0.7% vs avg name · 56% beat it (to 2026-11-16)     | 126 flags, 42 distinct · +0.8% vs avg name · 57% beat it (counts from 2026-11-16) | +0.4% before live · -1.0% live |

_Records as of 2026-12-18 (the latest flag night whose 5-session outcome is known; a flag resolves 5 clean sessions later, bad snapshots skipped). Backtest records are frozen (records/prelive_frozen.json). Live: a name flagged again within 5 sessions counts once (distinct); the stats are over the distinct flags. Vs similar-vol names: the same distinct flags against the average of names within 20 percentile points of the same 20-session volatility; the weak tag is judged on these._

_Quiet / busy rally left out tonight: 1 stretched-up ETF (too few similar-volatility peers to score) and 0 single stocks with no turnover reading._

_Experimental, not proven. Hedging unwinding = tonight's Skew/IV at z -1.5 or lower against the name's own norm, net of the board (as the Hedging column): protection being sold off. Quiet rally / busy rally = a single stock up 5% or more over the last 5 sessions, with options turnover below / at or above 1.2× (both experimental; their in-sample record is every distinct flag before the live start, against names of similar volatility, with a night-resampled 95% interval; quiet rally is removed from the email if its first 40 live flags average zero or more, or if the interval of its first 160 is not wholly below zero); z = that move over its 20-session realised vol, sector-rel = against its sector ETF, turnover = 5-session options premium over its 60-session average, crowded = at least 2 of: least put-skewed, hedging easing (z −1 or lower), Bull flow; fade active = the first down night with a 10+ rank drop while z is 1.5 or more. Washed out = down 5% or more with hedging at z +2 or more on its own norm. Puts closing = the fifth of names where puts made up most of the out-of-the-money positions closed in the previous session (volume matched against the drop in open interest): protection taken off. The record columns score each past flag 5 sessions later against the average name that night (prices from the option chains' implied forwards). The backtest is in-sample: the thresholds were picked on that same history, so it flatters the flags; the live column counts only flags raised since this block was added and is the one that matters. If the live record does not hold up, the block goes. Not a price forecast._

## Research detectors (not promoted)

- BOUNCE SETUP: unwind after stress (fired 12-17; stress peak 12-10)
- Call-skewed breadth 12% of 33 names (60-session pct 66%), speculative 0% · BABA call-skewed 3 nights (INVERTED); HIMS call-skewed 1 night (INVERTED); INTC call-skewed 1 night (INVERTED, INFORMED-LIKE); IREN call-skewed 1 night (INVERTED) · entering inverted: HIMS, INTC, IREN
- TOP SETUP: complacent 6 nights (deep_contango, board_easy, gex_pinned) — watching for first turn

_Research only: these detectors are scored in reports/research/summary.md and reach the email only once their record passes the promotion rule (n ≥ 30 distinct events, CI clear of 0, same sign as before live). Setup readings are early by design; the trigger is the timing signal. Describes positioning, not a price forecast._

## Rank v2 (shadow, unproven)

_Shadow rank under test (docs/ranking-v2.md): trend with the volatility tilt removed, smoothed over ~3 sessions; flow has no weight (Flow% shown only). Stocks and ETFs are ranked separately. It replaces nothing until it passes the promotion rule fixed in advance. Describes positioning; not a price forecast._

**Single stocks**

| v2 (of 37)   | Ticker   | Strength rank   | Trend%   | Vol 20d   | Flow% (not used)   |
|:-------------|:---------|:----------------|:---------|:----------|:-------------------|
| 1            | NET      | 7               | 100      | 5.3%      | 45                 |
| 2            | SNDK     | 12              | 58       | 6.6%      | 64                 |
| 3            | MRVL     | 11              | 69       | 5.2%      | 58                 |
| 4            | RIOT     | 5               | 61       | 6.3%      | 77                 |
| 5            | AVGO     | 3               | 94       | 4.0%      | 66                 |
| 6            | CRWD     | 27              | 91       | 3.8%      | 25                 |
| 7            | TSLA     | 4               | 62       | 5.2%      | 81                 |
| 8            | ARM      | 41              | 55       | 5.5%      | 21                 |
| 9            | AAPL     | 8               | 92       | 1.6%      | 48                 |
| 10           | AMZN     | 14              | 89       | 2.0%      | 43                 |
| 11           | UNH      | 38              | 75       | 1.4%      | 11                 |
| 12           | TSM      | 22              | 59       | 3.8%      | 48                 |
| 13           | IONQ     | 33              | 27       | 8.1%      | 55                 |
| 14           | QCOM     | 32              | 56       | 4.2%      | 39                 |
| 15           | RGTI     | 16              | 22       | 8.9%      | 80                 |
| 16           | NVDA     | 23              | 36       | 6.9%      | 60                 |
| 17           | WULF     | 13              | 30       | 8.3%      | 79                 |
| 18           | CRWV     | 31              | 33       | 8.0%      | 53                 |
| 19           | RKLB     | 28              | 28       | 5.4%      | 62                 |
| 20           | SMCI     | 42              | 42       | 4.9%      | 27                 |
| 21           | INTC     | 17              | 38       | 4.7%      | 69                 |
| 22           | QBTS     | 25              | 14       | 8.6%      | 73                 |
| 23           | GOOGL    | 40              | 44       | 2.5%      | 28                 |
| 24           | MARA     | 10              | 16       | 8.1%      | 90                 |
| 25           | CIFR     | 21              | 12       | 8.1%      | 77                 |
| 26           | MSTR     | 18              | 23       | 6.5%      | 76                 |
| 27           | GOOG     | 26              | 39       | 2.5%      | 57                 |
| 28           | EOSE     | 9               | 9        | 10.4%     | 96                 |
| 29           | CLSK     | 50              | 11       | 8.7%      | 4                  |
| 30           | NFLX     | 20              | 45       | 2.0%      | 60                 |
| 31           | AI       | 6               | 19       | 5.2%      | 100                |
| 32           | BABA     | 44              | 41       | 2.1%      | 22                 |
| 33           | IREN     | 24              | 5        | 8.1%      | 79                 |
| 34           | COIN     | 43              | 20       | 5.2%      | 35                 |
| 35           | OKLO     | 48              | 6        | 5.8%      | 18                 |
| 36           | SMR      | 46              | 2        | 6.3%      | 31                 |
| 37           | HIMS     | 47              | 8        | 3.1%      | 22                 |

**ETFs (ranked among ETFs only)**

| v2 (of 9)   | Ticker   | Strength rank   | Trend%   | Vol 20d   | Flow% (not used)   |
|:------------|:---------|:----------------|:---------|:----------|:-------------------|
| 1           | SPY      | 19              | 84       | 1.5%      | 39                 |
| 2           | SMH      | 39              | 50       | 3.6%      | 25                 |
| 3           | QQQ      | 35              | 67       | 2.0%      | 26                 |
| 4           | XLF      | 30              | 80       | 1.1%      | 28                 |
| 5           | ETHA     | 37              | 34       | 3.9%      | 38                 |
| 6           | IBIT     | 45              | 31       | 4.5%      | 26                 |
| 7           | TLT      | 36              | 52       | 0.7%      | 29                 |
| 8           | GLD      | 34              | 48       | 1.4%      | 38                 |
| 9           | SLV      | 29              | 25       | 3.0%      | 63                 |


---

# Flow Detail

## T4 — OTM Flow Summary (ranked by OTM Call/Put premium ratio)

|   Rank | Ticker   |   Premium Ratio |   Premium Ratio All |   Total Call Premium |   Total Put Premium |   Net Signed Premium |   Close Price | 1-Day Return   | 1-Week Return   | % Close to MA20   | % Close to MA50   | % Close to High   | % Close to Low   |   52 Week High |   52 Week Low |   MA20 | MA50   |
|-------:|:---------|----------------:|--------------------:|---------------------:|--------------------:|---------------------:|--------------:|:---------------|:----------------|:------------------|:------------------|:------------------|:-----------------|---------------:|--------------:|-------:|:-------|
|      1 | WULF     |           15.92 |                6.38 |            1,540,266 |              96,736 |              -54,259 |         10.82 | 1.31%          | -3.74%          | 0.53%             | -4.79%            | -63.74%           | 30.99%           |          29.84 |          8.26 |  10.76 | 11.36  |
|      2 | RIOT     |            3.49 |               52.92 |              801,680 |             230,014 |             -107,390 |         18.15 | 2.95%          | -1.31%          | 0.89%             | 10.13%            | -40.14%           | 57.83%           |          30.32 |         11.5  |  17.99 | 16.48  |
|      3 | IREN     |            3.16 |                0.18 |            5,036,099 |           1,591,929 |              722,923 |         13.97 | 1.67%          | -1.48%          | 2.10%             | -22.42%           | -80.24%           | 26.20%           |          70.71 |         11.07 |  13.68 | 18.01  |
|      3 | SPCX     |            3.16 |                4.27 |           28,463,957 |           9,004,328 |           -4,673,705 |        154.47 | -0.44%         | 0.31%           | 6.98%             | 9.01%             | -31.54%           | 47.35%           |         225.64 |        104.83 | 144.39 | 141.70 |
|      5 | MSTR     |            2.69 |                7.33 |           20,936,936 |           7,784,902 |           13,637,475 |         63.6  | -3.49%         | 7.52%           | -2.61%            | -35.17%           | -67.72%           | 23.14%           |         197    |         51.65 |  65.31 | 98.10  |
|      6 | TSLA     |            2.54 |                8.89 |           86,777,261 |          34,180,154 |           -9,529,050 |        385.83 | -1.95%         | -1.91%          | 0.27%             | 0.62%             | -17.80%           | 29.74%           |         469.4  |        297.38 | 384.79 | 383.44 |
|      7 | ANT      |            2.37 |                4.31 |           97,073,532 |          40,988,007 |           -5,433,595 |        154.16 | -1.84%         | -0.59%          | 18.96%            | N/A               | -4.76%            | 108.75%          |         161.87 |         73.85 | 129.58 | N/A    |
|      8 | INTC     |            2.12 |                0.19 |           22,502,473 |          10,638,249 |           13,679,322 |         58.44 | 2.40%          | -0.61%          | 2.16%             | -8.90%            | -58.95%           | 63.15%           |         142.35 |         35.82 |  57.2  | 64.15  |
|      9 | NFLX     |            2.08 |               45.24 |            4,829,329 |           2,323,312 |             -432,729 |         64.6  | -1.51%         | 4.99%           | 5.76%             | 3.80%             | -40.71%           | 14.21%           |         108.95 |         56.56 |  61.08 | 62.23  |
|     10 | RKLB     |            1.94 |                0.07 |            2,549,952 |           1,315,943 |             -289,056 |         54.21 | -3.96%         | -9.55%          | -4.83%            | -1.83%            | -64.10%           | 28.69%           |         151    |         42.12 |  56.95 | 55.22  |
|     11 | SNDK     |            1.83 |                0.14 |           23,383,374 |          12,806,059 |            3,201,642 |         87.7  | 0.27%          | -5.00%          | -3.21%            | -21.44%           | -70.20%           | 198.25%          |         294.3  |         29.41 |  90.61 | 111.63 |
|     12 | AVGO     |            1.79 |                6.15 |           23,873,487 |          13,307,258 |             -901,308 |        404.12 | 1.44%          | 3.34%           | 13.68%            | 19.10%            | -18.36%           | 45.37%           |         495    |        278    | 355.48 | 339.31 |
|     13 | MRVL     |            1.75 |                0.35 |            6,495,961 |           3,709,930 |              -72,327 |        161.91 | 0.81%          | -7.59%          | 3.18%             | -4.86%            | -50.92%           | 129.04%          |         329.88 |         70.69 | 156.93 | 170.19 |
|     14 | GOOG     |            1.74 |                0.03 |            7,683,935 |           4,426,091 |              292,665 |        285.76 | -1.19%         | 2.57%           | 2.20%             | -0.91%            | -29.35%           | 11.70%           |         404.47 |        255.82 | 279.61 | 288.39 |
|     15 | NVDA     |            1.7  |                0.17 |           82,011,062 |          48,141,526 |           10,409,588 |        141.85 | 0.01%          | 0.45%           | 3.43%             | -14.39%           | -41.71%           | 19.96%           |         243.37 |        118.25 | 137.15 | 165.70 |
|     16 | CRWV     |            1.66 |                0.14 |            7,984,833 |           4,798,288 |           -1,291,080 |         57.79 | 1.30%          | 4.11%           | 16.96%            | 12.91%            | -58.20%           | 54.52%           |         138.25 |         37.4  |  49.41 | 51.18  |
|     17 | TSM      |            1.62 |                0.06 |            8,472,089 |           5,239,483 |             -496,992 |        348.03 | -0.02%         | -1.98%          | -0.01%            | -7.07%            | -28.60%           | 16.53%           |         487.47 |        298.65 | 348.06 | 374.52 |
|     18 | QCOM     |            1.57 |                0.42 |            1,865,804 |           1,188,555 |             -154,815 |        164.41 | -0.27%         | -2.63%          | 1.83%             | -1.58%            | -36.75%           | 34.77%           |         259.92 |        121.99 | 161.45 | 167.05 |
|     19 | NET      |            1.48 |                3.55 |            3,502,441 |           2,361,761 |             -328,246 |        393.82 | -0.78%         | 5.07%           | 9.44%             | 22.59%            | -1.62%            | 147.95%          |         400.31 |        158.83 | 359.86 | 321.25 |
|     20 | AAPL     |            1.43 |                0.35 |           15,377,389 |          10,757,582 |           -2,362,120 |        343.76 | -0.55%         | 1.78%           | 0.32%             | -0.57%            | -4.73%            | 41.22%           |         360.83 |        243.42 | 342.68 | 345.72 |
|     21 | COIN     |            1.39 |                0.06 |            3,017,783 |           2,167,800 |              107,505 |         98.08 | -3.58%         | 4.71%           | -0.07%            | -19.88%           | -62.72%           | 15.80%           |         263.07 |         84.7  |  98.15 | 122.41 |
|     21 | GLD      |            1.39 |                0.01 |            8,130,155 |           5,855,862 |             -268,613 |        329.02 | -1.03%         | -1.49%          | -2.47%            | -6.15%            | -35.45%           | 4.80%            |         509.7  |        313.96 | 337.35 | 350.59 |
|     23 | XLF      |            1.38 |                1.81 |            1,165,261 |             846,720 |             -378,678 |         55.98 | -0.21%         | 1.95%           | 1.01%             | -0.48%            | -6.76%            | 17.43%           |          60.04 |         47.67 |  55.42 | 56.25  |
|     24 | AMZN     |            1.37 |                1.62 |           18,919,590 |          13,845,806 |            2,700,578 |        274.04 | -0.06%         | 3.65%           | 5.12%             | 6.18%             | -4.58%            | 39.82%           |         287.2  |        196    | 260.68 | 258.08 |
|     25 | CRWD     |            1.31 |                1.13 |            5,260,904 |           4,016,130 |              275,969 |        259.28 | -0.14%         | 1.62%           | 5.03%             | 8.36%             | -9.66%            | 202.61%          |         286.99 |         85.68 | 246.87 | 239.28 |
|     26 | IBIT     |            1.06 |                0.25 |            2,815,312 |           2,651,048 |             -341,943 |         27.52 | -2.06%         | 6.58%           | -1.01%            | -23.47%           | -50.50%           | 14.57%           |          55.6  |         24.02 |  27.8  | 35.96  |
|     27 | SPY      |            1.01 |                9.9  |          111,411,956 |         110,193,842 |            6,418,400 |        738.58 | -0.22%         | 1.54%           | 2.16%             | 0.09%             | -5.51%            | 17.37%           |         781.62 |        629.28 | 722.96 | 737.95 |
|     28 | BABA     |            0.84 |                0.02 |            1,573,065 |           1,865,897 |               57,104 |         83.26 | -2.38%         | -0.45%          | -2.75%            | -10.27%           | -54.03%           | 2.84%            |         181.1  |         80.96 |  85.62 | 92.79  |
|     29 | GOOGL    |            0.83 |                0.09 |           15,764,660 |          18,952,258 |            1,417,472 |        290.16 | -0.94%         | 2.72%           | 2.35%             | -0.44%            | -28.99%           | 12.03%           |         408.61 |        259    | 283.48 | 291.44 |
|     29 | TLT      |            0.83 |                0.04 |            3,887,843 |           4,669,121 |             -133,103 |         79.67 | 0.00%          | -0.83%          | -1.23%            | -1.47%            | -12.32%           | 4.24%            |          90.86 |         76.43 |  80.66 | 80.86  |
|     31 | ARM      |            0.81 |                0.01 |            2,083,146 |           2,578,381 |             -314,551 |        187.12 | 1.26%          | -4.16%          | 8.35%             | 0.23%             | -58.67%           | 87.08%           |         452.7  |        100.02 | 172.7  | 186.68 |
|     32 | SMH      |            0.76 |                0.07 |            9,636,319 |          12,760,742 |           -5,703,535 |        451.88 | 0.72%          | -3.98%          | 1.98%             | -4.84%            | -32.74%           | 25.57%           |         671.83 |        359.86 | 443.09 | 474.86 |
|     32 | QQQ      |            0.76 |                6.8  |           95,889,605 |         125,847,871 |            8,395,088 |        678.67 | -0.32%         | 0.11%           | 3.08%             | 1.01%             | -11.04%           | 22.15%           |         762.86 |        555.6  | 658.41 | 671.86 |
|     34 | UNH      |            0.75 |                0.75 |            4,055,042 |           5,389,926 |             -146,308 |        355.21 | 1.39%          | 2.28%           | 1.27%             | -5.37%            | -23.05%           | 38.77%           |         461.62 |        255.97 | 350.76 | 375.38 |
|     35 | ^VIX     |            0.01 |                0.25 |            9,811,223 |              87,701 |                    0 |         15.43 | 4.12%          | -11.27%         | -24.15%           | -27.47%           | -61.45%           | 11.81%           |          40.03 |         13.8  |  20.34 | 21.27  |

## T2 — Premium Ratio Leaderboard (all strikes, call subtotal ≥ $1,000,000)

|   Rank | Ticker   |   Premium Ratio |   Call Volume |   Call Premium |   Put Volume |   Put Premium |
|-------:|:---------|----------------:|--------------:|---------------:|-------------:|--------------:|
|      1 | RIOT     |           52.92 |        34,310 |      5,060,794 |        1,285 |        95,638 |
|      2 | NFLX     |           45.24 |        25,391 |     48,692,684 |       10,181 |     1,076,300 |
|      3 | SPY      |            9.9  |     2,582,080 |    442,603,010 |      220,930 |    44,702,497 |
|      4 | TSLA     |            8.89 |       374,730 |    109,442,510 |        3,934 |    12,310,996 |
|      5 | TSLL     |            8.64 |         5,296 |      2,320,018 |        7,553 |       268,423 |
|      6 | MSTR     |            7.33 |        55,242 |     15,923,719 |        8,947 |     2,173,284 |
|      7 | QQQ      |            6.8  |     1,353,825 |    404,966,554 |       38,397 |    59,556,495 |
|      8 | AVGO     |            6.15 |        76,824 |     29,065,187 |        3,018 |     4,723,936 |
|      9 | ANT      |            4.31 |       125,246 |    150,259,254 |       47,492 |    34,872,422 |
|     10 | SPCX     |            4.27 |        57,296 |     14,180,808 |       21,768 |     3,320,836 |
|     11 | NET      |            3.55 |         2,457 |      3,992,114 |        1,331 |     1,125,457 |
|     12 | AMZN     |            1.62 |        28,166 |     14,690,496 |        5,429 |     9,091,490 |
|     13 | CRWD     |            1.13 |         2,580 |      1,821,236 |        2,023 |     1,610,299 |
|     14 | UNH      |            0.75 |         1,016 |      2,444,209 |        3,955 |     3,262,719 |
|     15 | QCOM     |            0.42 |         3,887 |      1,096,515 |          465 |     2,619,800 |
|     16 | AAPL     |            0.35 |        22,300 |      6,667,245 |        2,592 |    18,934,286 |
|     16 | MRVL     |            0.35 |        10,540 |      3,846,947 |        1,130 |    11,122,525 |
|     18 | ^VIX     |            0.25 |        40,149 |      4,741,409 |      133,096 |    18,843,092 |
|     18 | IBIT     |            0.25 |        16,671 |      1,356,415 |        5,459 |     5,490,285 |
|     20 | INTC     |            0.19 |        55,517 |     15,828,752 |       18,465 |    81,761,075 |
|     21 | IREN     |            0.18 |        31,795 |      2,614,172 |        6,269 |    14,560,600 |
|     22 | NVDA     |            0.17 |       748,000 |    122,318,232 |      108,881 |   699,628,718 |
|     23 | CRWV     |            0.14 |        26,338 |      4,480,837 |        6,752 |    32,806,196 |
|     23 | SNDK     |            0.14 |        31,722 |     11,086,745 |        8,207 |    82,047,350 |
|     25 | GOOGL    |            0.09 |        22,911 |      8,425,149 |       13,621 |    94,283,626 |
|     26 | SMH      |            0.07 |        12,791 |      7,893,100 |        8,575 |   112,350,250 |
|     27 | TSM      |            0.06 |         5,046 |      4,697,755 |        6,805 |    78,019,072 |
|     28 | TLT      |            0.04 |        52,364 |      2,293,174 |       59,436 |    57,610,280 |
|     29 | GOOG     |            0.03 |        21,240 |      3,480,871 |        7,218 |   105,235,927 |
|     30 | GLD      |            0.01 |         3,680 |      2,204,987 |       20,514 |   173,758,335 |
|     30 | ARM      |            0.01 |         1,445 |      1,882,140 |       11,005 |   172,124,004 |

## T1 — Top 4 Premiums per Ticker (rows ≥ $250,000)

| Ticker   | Call Contract        |   Call Volume |   Call Premium | Put Contract         |   Put Volume |   Put Premium |
|:---------|:---------------------|--------------:|---------------:|:---------------------|-------------:|--------------:|
| AAPL     | AAPL261230C00290000  |           364 |      1,975,792 | AAPL261230P00425000  |          612 |     4,942,512 |
| AAPL     | AAPL270115C00200000  |           112 |      1,625,232 | AAPL261230P00415000  |          698 |     4,932,068 |
| AAPL     | AAPL261230C00345000  |        10,895 |      1,547,090 | AAPL261230P00420000  |          646 |     4,881,822 |
| AAPL     | AAPL261228C00342500  |        10,929 |      1,519,131 | AAPL261230P00410000  |          636 |     4,177,884 |
| AMZN     | AMZN270115C00272500  |         6,276 |      4,889,004 | AMZN270219P00270000  |        2,171 |     2,626,910 |
| AMZN     | AMZN270219C00260000  |         1,644 |      3,953,820 | AMZN270115P00325000  |          484 |     2,429,680 |
| AMZN     | AMZN270219C00265000  |         1,472 |      3,069,120 | AMZN270219P00265000  |        2,290 |     2,331,220 |
| AMZN     | AMZN261228C00272500  |        18,774 |      2,778,552 | AMZN270115P00310000  |          484 |     1,703,680 |
| ANT      | ANT270219C00140000   |        34,585 |     85,563,290 | ANT270219P00220000   |        2,504 |    16,791,824 |
| ANT      | ANT270219C00160000   |        35,670 |     49,938,000 | ANT261231P00155000   |       17,982 |     8,181,810 |
| ANT      | ANT261231C00155000   |        22,872 |      8,462,640 | ANT261231P00150000   |       22,096 |     5,037,888 |
| ANT      | ANT261231C00160000   |        32,119 |      6,295,324 | ANT270115P00155000   |        4,910 |     4,860,900 |
| ARM      | ARM270115C00095000   |            97 |        852,824 | ARM270115P00360000   |        5,827 |   101,669,496 |
| ARM      | ARM270115C00180000   |           272 |        410,176 | ARM270115P00420000   |        1,920 |    44,707,200 |
| ARM      | ARM270115C00185000   |           320 |        373,440 | ARM270115P00280000   |        2,606 |    24,861,240 |
| ARM      | ARM261231C00190000   |           756 |        245,700 | ARM270219P00175000   |          652 |       886,068 |
| AVGO     | AVGO261228C00400000  |        29,267 |     11,033,659 | AVGO270122P00390000  |        1,820 |     1,820,000 |
| AVGO     | AVGO261228C00397500  |        13,341 |      8,778,378 | AVGO270115P00420000  |          558 |     1,295,676 |
| AVGO     | AVGO261228C00402500  |        34,050 |      4,767,000 | AVGO270219P00410000  |          358 |       973,760 |
| AVGO     | AVGO270115C00125000  |           166 |      4,486,150 | AVGO270219P00400000  |          282 |       634,500 |
| BABA     | BABA270219C00080000  |           361 |        270,750 | BABA270115P00120000  |        4,690 |    17,226,370 |
| BABA     | BABA270115C00085000  |           996 |        229,080 | BABA270115P00130000  |        2,325 |    10,788,000 |
| BABA     | BABA270129C00084000  |           407 |        156,695 | BABA270115P00115000  |        2,210 |     7,226,700 |
| BABA     | BABA270219C00085000  |           278 |        140,390 | BABA270115P00150000  |        1,080 |     7,144,200 |
| CIFR     | CIFR261231C00007000  |         5,978 |        257,054 | CIFR270108P00007000  |          637 |        26,117 |
| COIN     | COIN261231C00100000  |         1,481 |        248,808 | COIN270115P00160000  |        1,340 |     8,293,260 |
| COIN     | COIN270108C00100000  |           647 |        239,390 | COIN270115P00145000  |          822 |     3,896,280 |
| COIN     | COIN270115C00100000  |           442 |        229,840 | COIN270115P00250000  |          115 |     1,746,735 |
| COIN     | COIN261231C00098500  |           910 |        209,300 | COIN270115P00150000  |          250 |     1,316,250 |
| CRWD     | CRWD261231C00260000  |         1,010 |        489,850 | CRWD270115P00250000  |          957 |       765,600 |
| CRWD     | CRWD270219C00250000  |           177 |        465,510 | CRWD270219P00220000  |          697 |       431,443 |
| CRWD     | CRWD270108C00255000  |           360 |        440,280 | CRWD270219P00230000  |          242 |       210,056 |
| CRWD     | CRWD270115C00282500  |         1,033 |        425,596 | CRWD270129P00260000  |          127 |       203,200 |
| CRWV     | CRWV261231C00057000  |         5,774 |      1,316,472 | CRWV270115P00100000  |        3,471 |    14,831,583 |
| CRWV     | CRWV261231C00060000  |        12,413 |      1,204,061 | CRWV270115P00120000  |        1,555 |     9,754,515 |
| CRWV     | CRWV261231C00058000  |         5,804 |      1,021,504 | CRWV270115P00110000  |        1,276 |     6,728,348 |
| CRWV     | CRWV270122C00060000  |         2,347 |        938,800 | CRWV270115P00090000  |          450 |     1,491,750 |
| ETHA     | ETHA270115C00031500  |           321 |        138,672 | ETHA270115P00040000  |        1,262 |       694,100 |
| GLD      | GLD270107C00330000   |         1,511 |        704,126 | GLD270115P00425000   |        9,029 |    87,310,430 |
| GLD      | GLD270219C00350000   |         1,305 |        695,565 | GLD270115P00400000   |        7,076 |    50,522,640 |
| GLD      | GLD270219C00345000   |           632 |        419,016 | GLD261231P00400000   |        3,784 |    26,809,640 |
| GLD      | GLD261228C00312000   |           232 |        386,280 | GLD270115P00475000   |          625 |     9,115,625 |
| GOOG     | GOOG270115C00300000  |         5,057 |      1,471,587 | GOOG270115P00480000  |        4,422 |    85,172,142 |
| GOOG     | GOOG261231C00285000  |         2,057 |        756,976 | GOOG270115P00360000  |        1,205 |     8,742,275 |
| GOOG     | GOOG261231C00290000  |         4,330 |        684,140 | GOOG270115P00355000  |        1,035 |     7,006,950 |
| GOOG     | GOOG261231C00295000  |         9,796 |        568,168 | GOOG270115P00365000  |          556 |     4,314,560 |
| GOOGL    | GOOGL261231C00290000 |         8,615 |      2,920,485 | GOOGL270115P00360000 |        6,050 |    42,501,250 |
| GOOGL    | GOOGL270115C00300000 |         6,115 |      2,678,370 | GOOGL270115P00370000 |        2,698 |    21,111,850 |
| GOOGL    | GOOGL261228C00287500 |         6,168 |      1,542,000 | GOOGL270115P00355000 |        3,183 |    20,664,036 |
| GOOGL    | GOOGL270108C00290000 |         2,013 |      1,284,294 | GOOGL270115P00350000 |        1,690 |    10,006,490 |
| HIMS     | HIMS261231C00013000  |         1,412 |         33,888 | HIMS270219P00033000  |          324 |       651,888 |
| HIMS     | HIMS261231C00012500  |           645 |         32,895 | HIMS270115P00025000  |          324 |       392,688 |
| IBIT     | IBIT270115C00027000  |         3,240 |        563,760 | IBIT270115P00040000  |        2,206 |     2,768,530 |
| IBIT     | IBIT261231C00028000  |         7,952 |        310,128 | IBIT261231P00033000  |        2,631 |     1,460,205 |
| IBIT     | IBIT270219C00032000  |         2,927 |        260,503 | IBIT270219P00047000  |          402 |       785,910 |
| IBIT     | IBIT261231C00027000  |         2,552 |        222,024 | IBIT261228P00049000  |          220 |       475,640 |
| INTC     | INTC270115C00060000  |        19,978 |      5,154,324 | INTC270115P00100000  |        8,690 |    36,411,100 |
| INTC     | INTC270108C00057000  |        15,343 |      4,909,760 | INTC270115P00105000  |        5,455 |    25,583,950 |
| INTC     | INTC270219C00065000  |        10,775 |      4,040,625 | INTC270115P00110000  |        2,205 |    11,432,925 |
| INTC     | INTC270108C00060000  |         9,421 |      1,724,043 | INTC270115P00097500  |        2,115 |     8,333,100 |
| IONQ     | IONQ270219C00030000  |           358 |        124,226 | IONQ261231P00039000  |          300 |       291,000 |
| IONQ     | IONQ270115C00030000  |           578 |        105,196 | IONQ261231P00038500  |          308 |       285,516 |
| IREN     | IREN261231C00014000  |        16,935 |        914,490 | IREN270115P00037000  |        2,467 |     5,735,775 |
| IREN     | IREN270115C00014000  |         5,893 |        754,304 | IREN270115P00050000  |        1,115 |     4,047,450 |
| IREN     | IREN270219C00017000  |         3,477 |        500,688 | IREN270115P00030000  |        1,865 |     3,030,625 |
| IREN     | IREN261231C00013500  |         5,490 |        444,690 | IREN270115P00035000  |          822 |     1,746,750 |
| MRVL     | MRVL261231C00160000  |         2,881 |      1,426,095 | MRVL270115P00260000  |          400 |     3,972,000 |
| MRVL     | MRVL261231C00165000  |         4,609 |      1,143,032 | MRVL270115P00280000  |          305 |     3,641,700 |
| MRVL     | MRVL261231C00162500  |         2,094 |        732,900 | MRVL270115P00250000  |          280 |     2,501,800 |
| MRVL     | MRVL270108C00165000  |           956 |        544,920 | MRVL270115P00230000  |          145 |     1,007,025 |
| MSTR     | MSTR270115C00065000  |        25,575 |     11,125,125 | MSTR270115P00059000  |        2,574 |       702,702 |
| MSTR     | MSTR261231C00066000  |        14,190 |      1,688,610 | MSTR270115P00062500  |        1,406 |       639,730 |
| MSTR     | MSTR261231C00062500  |         6,157 |      1,674,704 | MSTR270115P00055000  |        2,608 |       425,104 |
| MSTR     | MSTR261231C00065000  |         9,320 |      1,435,280 | MSTR261231P00063000  |        2,359 |       405,748 |
| NET      | NET261231C00400000   |         2,307 |      1,176,570 | NET270108P00385000   |          590 |       674,960 |
| NET      | NET261231C00205000   |            62 |      1,161,508 | NET270108P00355000   |          593 |       156,552 |
| NET      | NET261231C00200000   |            50 |        961,600 | NET270219P00320000   |          133 |       148,295 |
| NET      | NET261231C00210000   |            38 |        692,436 | NET270219P00480000   |           15 |       145,650 |
| NFLX     | NFLX270115C00041000  |        10,008 |     23,889,096 | NFLX261231P00065000  |        3,128 |       290,904 |
| NFLX     | NFLX270115C00040000  |         5,004 |     12,429,936 | NFLX261231P00064000  |        5,610 |       269,280 |
| NFLX     | NFLX270115C00042000  |         5,004 |     11,449,152 | NFLX270115P00065000  |        1,387 |       260,756 |
| NFLX     | NFLX270115C00065000  |         5,375 |        924,500 | NFLX270219P00110000  |           56 |       255,360 |
| NVDA     | NVDA261228C00140000  |       298,347 |     56,089,236 | NVDA270115P00200000  |       48,840 |   284,737,200 |
| NVDA     | NVDA261228C00141000  |       340,943 |     28,298,269 | NVDA270115P00210000  |       21,235 |   143,845,890 |
| NVDA     | NVDA261228C00139000  |        92,387 |     26,145,521 | NVDA270115P00205000  |       21,793 |   137,731,760 |
| NVDA     | NVDA270219C00150000  |        16,323 |     11,785,206 | NVDA270115P00220000  |       17,013 |   133,313,868 |
| OKLO     | OKLO270115C00020000  |         1,803 |        288,480 | OKLO270115P00075000  |          216 |     1,182,384 |
| OKLO     | OKLO261231C00021000  |         1,154 |         46,160 | OKLO270115P00045000  |          210 |       519,540 |
| QCOM     | QCOM270115C00165000  |           870 |        574,200 | QCOM270115P00210000  |          280 |     1,321,600 |
| QCOM     | QCOM270108C00165000  |           367 |        177,995 | QCOM270115P00240000  |           75 |       579,000 |
| QCOM     | QCOM261231C00165000  |           734 |        177,628 | QCOM270115P00220000  |           80 |       457,600 |
| QCOM     | QCOM261231C00170000  |         1,916 |        166,692 | QCOM270115P00250000  |           30 |       261,600 |
| QQQ      | QQQ261228C00676000   |       458,600 |    135,745,600 | QQQ270115P00730000   |        3,837 |    19,457,427 |
| QQQ      | QQQ261228C00675000   |       301,567 |    123,039,336 | QQQ270115P00677000   |       18,332 |    16,113,828 |
| QQQ      | QQQ261228C00677000   |       489,591 |     94,980,654 | QQQ270115P00720000   |        3,255 |    13,866,300 |
| QQQ      | QQQ261228C00674000   |       104,067 |     51,200,964 | QQQ270219P00640000   |       12,973 |    10,118,940 |
| RIOT     | RIOT270115C00016000  |        18,703 |      4,245,581 | RIOT270115P00016000  |          956 |        39,196 |
| RIOT     | RIOT261231C00018000  |         8,980 |        556,760 | RIOT270219P00019000  |          107 |        28,248 |
| RIOT     | RIOT261231C00018500  |         6,627 |        258,453 | RIOT261231P00019000  |          222 |        28,194 |
| RKLB     | RKLB270219C00055000  |           533 |        298,480 | RKLB270115P00165000  |        1,000 |    11,060,000 |
| RKLB     | RKLB261231C00055000  |         2,908 |        284,984 | RKLB270115P00080000  |          768 |     2,000,640 |
| RKLB     | RKLB270129C00058000  |           683 |        201,485 | RKLB270115P00130000  |          100 |       758,000 |
| RKLB     | RKLB270115C00055000  |           671 |        200,629 | RKLB270115P00090000  |          116 |       414,700 |
| SLV      | SLV270219C00027000   |           214 |        233,688 | SLV261231P00045000   |        3,232 |     2,359,360 |
| SLV      | SLV270219C00026000   |           192 |        227,904 | SLV270115P00052000   |        1,586 |     2,307,630 |
| SLV      | SLV270115C00040000   |         3,377 |        226,259 | SLV270115P00095000   |          400 |     2,292,000 |
| SLV      | SLV270122C00034000   |           405 |        169,695 | SLV270115P00051500   |        1,507 |     2,109,800 |
| SMH      | SMH270104C00450000   |         4,167 |      3,533,616 | SMH270115P00580000   |        4,275 |    55,959,750 |
| SMH      | SMH261228C00445000   |         4,382 |      2,112,124 | SMH270115P00595000   |        2,000 |    29,180,000 |
| SMH      | SMH270115C00485000   |         2,211 |      1,160,775 | SMH270115P00550000   |        1,500 |    15,142,500 |
| SMH      | SMH261228C00447500   |         2,031 |      1,086,585 | SMH270115P00600000   |          800 |    12,068,000 |
| SNDK     | SNDK270115C00090000  |         8,523 |      4,602,420 | SNDK270115P00206250  |        3,483 |    41,378,040 |
| SNDK     | SNDK261231C00086000  |         5,998 |      2,219,260 | SNDK270115P00175000  |        2,704 |    23,876,320 |
| SNDK     | SNDK261231C00085000  |         5,122 |      2,151,240 | SNDK270115P00200000  |          770 |     8,767,990 |
| SNDK     | SNDK261231C00090000  |        12,079 |      2,113,825 | SNDK270115P00151250  |        1,250 |     8,025,000 |
| SPCX     | SPCX270115C00152500  |         8,993 |      6,025,310 | SPCX261228P00155000  |       15,509 |       915,031 |
| SPCX     | SPCX261231C00155000  |        16,641 |      3,145,149 | SPCX270219P00130000  |        3,119 |       857,725 |
| SPCX     | SPCX261228C00152500  |        13,289 |      2,511,621 | SPCX270115P00150000  |        2,460 |       806,880 |
| SPCX     | SPCX261230C00155000  |        18,373 |      2,498,728 | SPCX270219P00155000  |          680 |       741,200 |
| SPY      | SPY261228C00737000   |       870,694 |    164,561,166 | SPY270129P00754000   |       11,432 |    20,211,776 |
| SPY      | SPY261228C00736000   |       468,248 |    134,855,424 | SPY261229P00738000   |       74,084 |     9,927,256 |
| SPY      | SPY261228C00738000   |     1,117,233 |     94,964,805 | SPY261228P00740000   |       68,087 |     7,898,092 |
| SPY      | SPY261228C00735000   |       125,905 |     48,221,615 | SPY261229P00737000   |       67,327 |     6,665,373 |
| TLT      | TLT270115C00080000   |        15,360 |      1,075,200 | TLT270115P00090000   |       30,010 |    30,910,300 |
| TLT      | TLT270219C00079000   |         2,299 |        413,820 | TLT270115P00087000   |       19,516 |    14,246,680 |
| TLT      | TLT270129C00085000   |        31,688 |        411,944 | TLT270115P00095000   |        6,040 |     9,241,200 |
| TLT      | TLT270219C00080000   |         3,017 |        392,210 | TLT270115P00088000   |        3,870 |     3,212,100 |
| TSLA     | TSLA270219C00400000  |        21,164 |     42,222,180 | TSLA261230P00400000  |        3,078 |     4,493,880 |
| TSLA     | TSLA261228C00382500  |       101,931 |     34,758,471 | TSLA270115P00500000  |          228 |     2,688,576 |
| TSLA     | TSLA261228C00385000  |       226,043 |     18,309,483 | TSLA270219P00490000  |          243 |     2,595,240 |
| TSLA     | TSLA261228C00380000  |        25,592 |     14,152,376 | TSLA270115P00450000  |          385 |     2,533,300 |
| TSLL     | TSLL270115C00005000  |         4,522 |      2,052,988 | TSLL270108P00009500  |        2,804 |       140,200 |
| TSLL     | TSLL270115C00006000  |           774 |        267,030 | TSLL261231P00009500  |        4,749 |       128,223 |
| TSM      | TSM270115C00120000   |            93 |      2,101,149 | TSM270115P00450000   |        2,928 |    29,824,608 |
| TSM      | TSM270122C00255000   |           100 |        898,100 | TSM270115P00460000   |        2,484 |    27,959,904 |
| TSM      | TSM270115C00380000   |         2,964 |        886,236 | TSM270115P00500000   |        1,051 |    15,964,690 |
| TSM      | TSM261231C00350000   |         1,889 |        812,270 | TSM270115P00470000   |          342 |     4,269,870 |
| UNH      | UNH270219C00360000   |           553 |        984,340 | UNH270115P00350000   |        1,427 |     1,379,909 |
| UNH      | UNH261231C00332500   |           240 |        533,520 | UNH270115P00340000   |        1,657 |       977,630 |
| UNH      | UNH261231C00225000   |            37 |        475,857 | UNH270129P00335000   |          600 |       477,000 |
| UNH      | UNH261231C00330000   |           186 |        450,492 | UNH270219P00350000   |          271 |       428,180 |
| WULF     | WULF270115C00013000  |        25,872 |        543,312 | WULF270115P00014000  |          211 |        70,685 |
| WULF     | WULF270219C00011000  |         2,768 |        337,696 | WULF270129P00014000  |          197 |        67,374 |
| XLF      | XLF270115C00056000   |         6,645 |        551,535 | XLF270115P00055000   |        8,726 |       305,410 |
| ^VIX     | VIX270120C00017000   |        13,114 |      1,914,644 | VIX270120P00018000   |       60,077 |     7,689,856 |
| ^VIX     | VIX270120C00018000   |        13,712 |      1,563,168 | VIX270120P00021000   |       15,538 |     5,671,370 |
| ^VIX     | VIX270120C00020000   |        10,125 |        739,125 | VIX270120P00017000   |       45,274 |     2,942,810 |
| ^VIX     | VIX270217C00020000   |         3,198 |        524,472 | VIX270120P00019000   |       12,207 |     2,539,056 |

## T3 — Top 3 OTM Premiums per Ticker (rows ≥ $250,000)

| Ticker   | Call Contract        |   Call Volume |   Call Premium | Put Contract         |   Put Volume |   Put Premium |
|:---------|:---------------------|--------------:|---------------:|:---------------------|-------------:|--------------:|
| AAPL     | AAPL261230C00345000  |        10,895 |      1,547,090 | AAPL270115P00330000  |        7,336 |     1,342,488 |
| AAPL     | AAPL270115C00360000  |        12,028 |      1,323,080 | AAPL261230P00342500  |        6,045 |       816,075 |
| AAPL     | AAPL270219C00370000  |         3,048 |      1,258,824 | AAPL270115P00340000  |        1,539 |       661,770 |
| AMZN     | AMZN270219C00280000  |         2,085 |      2,679,225 | AMZN270219P00270000  |        2,171 |     2,626,910 |
| AMZN     | AMZN261231C00275000  |         8,583 |      1,793,847 | AMZN270219P00265000  |        2,290 |     2,331,220 |
| AMZN     | AMZN261230C00275000  |         9,898 |      1,534,190 | AMZN270122P00270000  |        1,724 |       982,680 |
| ANT      | ANT270219C00160000   |        35,670 |     49,938,000 | ANT261231P00150000   |       22,096 |     5,037,888 |
| ANT      | ANT261231C00155000   |        22,872 |      8,462,640 | ANT270108P00150000   |        5,292 |     2,836,512 |
| ANT      | ANT261231C00160000   |        32,119 |      6,295,324 | ANT261231P00152500   |        7,686 |     2,536,380 |
| ARM      | ARM261231C00190000   |           756 |        245,700 | ARM270219P00175000   |          652 |       886,068 |
| ARM      | ARM261231C00187500   |           374 |        160,820 | ARM270219P00170000   |          216 |       261,144 |
| AVGO     | AVGO261230C00405000  |         6,322 |      2,718,460 | AVGO270122P00390000  |        1,820 |     1,820,000 |
| AVGO     | AVGO270115C00420000  |         3,058 |      2,394,414 | AVGO270219P00400000  |          282 |       634,500 |
| AVGO     | AVGO270219C00420000  |         1,202 |      2,316,254 | AVGO270219P00390000  |          325 |       593,125 |
| BABA     | BABA270115C00085000  |           996 |        229,080 | BABA270219P00075000  |        2,632 |       502,712 |
| COIN     | COIN261231C00100000  |         1,481 |        248,808 | COIN270219P00095000  |          369 |       338,004 |
| CRWD     | CRWD261231C00260000  |         1,010 |        489,850 | CRWD270115P00250000  |          957 |       765,600 |
| CRWD     | CRWD270115C00282500  |         1,033 |        425,596 | CRWD270219P00220000  |          697 |       431,443 |
| CRWD     | CRWD270219C00270000  |           245 |        418,950 | CRWD270219P00230000  |          242 |       210,056 |
| CRWV     | CRWV261231C00060000  |        12,413 |      1,204,061 | CRWV261231P00055000  |        6,414 |       487,464 |
| CRWV     | CRWV261231C00058000  |         5,804 |      1,021,504 | CRWV270219P00050000  |        1,252 |       475,760 |
| CRWV     | CRWV270122C00060000  |         2,347 |        938,800 | CRWV261231P00056000  |        4,249 |       454,643 |
| GLD      | GLD270107C00330000   |         1,511 |        704,126 | GLD261231P00325000   |        5,358 |       755,478 |
| GLD      | GLD270219C00350000   |         1,305 |        695,565 | GLD270115P00325000   |          796 |       409,940 |
| GLD      | GLD270219C00345000   |           632 |        419,016 | GLD270115P00320000   |        1,046 |       366,100 |
| GOOG     | GOOG270115C00300000  |         5,057 |      1,471,587 | GOOG270219P00265000  |          384 |       294,528 |
| GOOG     | GOOG261231C00290000  |         4,330 |        684,140 | GOOG270219P00270000  |          304 |       285,760 |
| GOOG     | GOOG261231C00295000  |         9,796 |        568,168 | GOOG270205P00255000  |          718 |       270,686 |
| GOOGL    | GOOGL270115C00300000 |         6,115 |      2,678,370 | GOOGL270219P00285000 |        6,161 |     8,563,790 |
| GOOGL    | GOOGL261231C00295000 |         7,658 |      1,148,700 | GOOGL270108P00285000 |        3,271 |     1,242,980 |
| GOOGL    | GOOGL270219C00295000 |           682 |      1,084,380 | GOOGL270108P00290000 |        1,618 |       912,552 |
| IBIT     | IBIT261231C00028000  |         7,952 |        310,128 | IBIT270115P00027000  |        1,936 |       218,768 |
| IBIT     | IBIT270219C00032000  |         2,927 |        260,503 | IBIT270115P00026000  |        2,532 |       194,964 |
| INTC     | INTC270115C00060000  |        19,978 |      5,154,324 | INTC270219P00055000  |       11,062 |     4,557,544 |
| INTC     | INTC270219C00065000  |        10,775 |      4,040,625 | INTC261231P00058000  |        7,808 |       874,496 |
| INTC     | INTC270108C00060000  |         9,421 |      1,724,043 | INTC270219P00050000  |        2,464 |       576,576 |
| IREN     | IREN261231C00014000  |        16,935 |        914,490 | IREN270219P00011000  |        4,825 |       496,975 |
| IREN     | IREN270115C00014000  |         5,893 |        754,304 | IREN261231P00013500  |        3,639 |       120,087 |
| IREN     | IREN270219C00017000  |         3,477 |        500,688 | IREN270219P00013000  |          531 |        98,235 |
| MRVL     | MRVL261231C00165000  |         4,609 |      1,143,032 | MRVL261231P00160000  |        1,413 |       394,227 |
| MRVL     | MRVL261231C00162500  |         2,094 |        732,900 | MRVL270108P00157500  |          575 |       307,625 |
| MRVL     | MRVL270108C00165000  |           956 |        544,920 | MRVL270219P00160000  |          199 |       281,585 |
| MSTR     | MSTR270115C00065000  |        25,575 |     11,125,125 | MSTR270115P00059000  |        2,574 |       702,702 |
| MSTR     | MSTR261231C00066000  |        14,190 |      1,688,610 | MSTR270115P00062500  |        1,406 |       639,730 |
| MSTR     | MSTR261231C00065000  |         9,320 |      1,435,280 | MSTR270115P00055000  |        2,608 |       425,104 |
| NET      | NET261231C00400000   |         2,307 |      1,176,570 | NET270108P00385000   |          590 |       674,960 |
| NET      | NET270219C00400000   |           141 |        531,852 | NET270108P00355000   |          593 |       156,552 |
| NFLX     | NFLX270115C00065000  |         5,375 |        924,500 | NFLX261231P00064000  |        5,610 |       269,280 |
| NFLX     | NFLX261231C00065000  |         9,982 |        578,956 | NFLX270122P00064000  |          619 |       195,604 |
| NFLX     | NFLX270122C00065000  |         1,408 |        478,720 | NFLX270219P00062500  |          532 |       167,580 |
| NVDA     | NVDA270219C00150000  |        16,323 |     11,785,206 | NVDA270219P00130000  |       18,066 |     9,249,792 |
| NVDA     | NVDA270219C00145000  |         6,311 |      5,900,785 | NVDA270115P00130000  |       24,062 |     4,643,966 |
| NVDA     | NVDA261230C00142000  |        29,562 |      5,528,094 | NVDA270219P00135000  |        4,010 |     2,726,800 |
| QCOM     | QCOM270115C00165000  |           870 |        574,200 | QCOM270219P00160000  |          243 |       253,935 |
| QQQ      | QQQ270115C00692000   |        20,599 |     10,258,302 | QQQ270115P00677000   |       18,332 |    16,113,828 |
| QQQ      | QQQ261229C00679000   |        40,407 |      8,929,947 | QQQ270219P00640000   |       12,973 |    10,118,940 |
| QQQ      | QQQ261229C00680000   |        49,385 |      8,395,450 | QQQ261229P00678000   |       31,550 |     5,615,900 |
| RIOT     | RIOT261231C00018500  |         6,627 |        258,453 | RIOT270115P00016000  |          956 |        39,196 |
| RKLB     | RKLB270219C00055000  |           533 |        298,480 | RKLB270129P00050000  |          477 |       104,940 |
| RKLB     | RKLB261231C00055000  |         2,908 |        284,984 | RKLB270115P00050000  |          695 |        99,385 |
| SMH      | SMH270115C00485000   |         2,211 |      1,160,775 | SMH270104P00450000   |        4,164 |     3,934,980 |
| SMH      | SMH270219C00495000   |           678 |        846,822 | SMH270219P00430000   |          598 |     1,121,848 |
| SMH      | SMH270115C00500000   |         2,595 |        713,625 | SMH270108P00330000   |       56,808 |       795,312 |
| SNDK     | SNDK270115C00090000  |         8,523 |      4,602,420 | SNDK261231P00085000  |        9,656 |     1,400,120 |
| SNDK     | SNDK261231C00090000  |        12,079 |      2,113,825 | SNDK261231P00087000  |        5,043 |     1,149,804 |
| SNDK     | SNDK270219C00105000  |         3,266 |      1,975,930 | SNDK270219P00070000  |        2,072 |       808,080 |
| SPCX     | SPCX261231C00155000  |        16,641 |      3,145,149 | SPCX270219P00130000  |        3,119 |       857,725 |
| SPCX     | SPCX261230C00155000  |        18,373 |      2,498,728 | SPCX270115P00150000  |        2,460 |       806,880 |
| SPCX     | SPCX270219C00165000  |         2,567 |      1,822,570 | SPCX270219P00150000  |          750 |       649,500 |
| SPY      | SPY261229C00739000   |       130,754 |     22,620,442 | SPY261229P00738000   |       74,084 |     9,927,256 |
| SPY      | SPY261229C00740000   |        91,260 |     11,590,020 | SPY261229P00737000   |       67,327 |     6,665,373 |
| SPY      | SPY261231C00740000   |        29,214 |      8,442,846 | SPY270219P00700000   |        7,970 |     3,977,030 |
| TLT      | TLT270115C00080000   |        15,360 |      1,075,200 | TLT270205P00079500   |       25,589 |     2,584,489 |
| TLT      | TLT270129C00085000   |        31,688 |        411,944 | TLT270205P00078000   |       25,602 |     1,152,090 |
| TLT      | TLT270219C00080000   |         3,017 |        392,210 | TLT270219P00078000   |        3,763 |       233,306 |
| TSLA     | TSLA270219C00400000  |        21,164 |     42,222,180 | TSLA270115P00380000  |        2,357 |     2,357,000 |
| TSLA     | TSLA261231C00390000  |         7,402 |      2,553,690 | TSLA261230P00382500  |        8,204 |     2,165,856 |
| TSLA     | TSLA270115C00390000  |         2,147 |      2,441,139 | TSLA261231P00380000  |        5,372 |     1,514,904 |
| TSM      | TSM270115C00380000   |         2,964 |        886,236 | TSM270115P00340000   |          583 |       527,615 |
| TSM      | TSM261231C00350000   |         1,889 |        812,270 | TSM270115P00305000   |        2,881 |       443,674 |
| TSM      | TSM270115C00350000   |           632 |        799,480 | TSM270219P00330000   |          286 |       348,920 |
| UNH      | UNH270219C00360000   |           553 |        984,340 | UNH270115P00350000   |        1,427 |     1,379,909 |
| UNH      | UNH270115C00360000   |           338 |        341,380 | UNH270115P00340000   |        1,657 |       977,630 |
| UNH      | UNH270115C00370000   |           472 |        312,464 | UNH270129P00335000   |          600 |       477,000 |
| WULF     | WULF270115C00013000  |        25,872 |        543,312 | WULF261231P00010500  |        1,228 |        28,244 |
| WULF     | WULF270219C00011000  |         2,768 |        337,696 | WULF270219P00007000  |        1,001 |        19,019 |
| XLF      | XLF270115C00056000   |         6,645 |        551,535 | XLF270115P00055000   |        8,726 |       305,410 |
| ^VIX     | VIX270120C00017000   |        13,114 |      1,914,644 | VIX270217P00015000   |        5,182 |        62,184 |
| ^VIX     | VIX270120C00018000   |        13,712 |      1,563,168 | VIXW261230P00015000  |        3,120 |        12,480 |
| ^VIX     | VIX270120C00020000   |        10,125 |        739,125 | VIXW270106P00015000  |        1,764 |         7,056 |

*premium = volume × lastPrice × 100 · OTM = calls strike>spot, puts strike<spot · T4 uses the cleaned chain: ≥2 DTE, OTM only, leveraged ETFs folded into their underlying, ^VIX ratio inverted · Net Signed Premium = bought calls/sold puts minus sold calls/bought puts, side from lastPrice vs bid/ask (prints outside the closing quote are not signed) · generated by options-flow-pipeline*

---

**Data quality:** requested: 56 · fetched: 56 · failed: 0 · gated: 10 · coverage: 71% quoted · 88% OI · stale volume: 17,071 contracts (32% of premium) dropped · run: scheduled 17:23 ET 12-28 · started 17:53 ET 12-28 (+30m)

_Signal check (full history, 2026-06-18 to 2026-12-18, single stocks): IC = average nightly rank correlation between a score and the following move. The interval is a block bootstrap over the overlapping windows; "separate windows" counts non-overlapping ones, the real sample size. A score whose IC flips sign between rising and falling baskets (both sides ±0.03 or more) is tracking market exposure. Describes the past; not a price forecast._

| Score                     | Horizon     | IC    | 95% interval   | Separate windows   | Rising baskets   | Falling baskets   | Sign flips            |
|:--------------------------|:------------|:------|:---------------|:-------------------|:-----------------|:------------------|:----------------------|
| Composite (strength rank) | 5 sessions  | -0.03 | -0.10 to +0.05 | 24                 | -0.05            | -0.01             | no                    |
| Trend                     | 5 sessions  | +0.00 | -0.10 to +0.10 | 24                 | -0.02            | +0.01             | no                    |
| Flow                      | 5 sessions  | -0.01 | -0.06 to +0.04 | 24                 | -0.06            | +0.02             | no                    |
| Rank v2 (shadow)          | 5 sessions  | +0.06 | +0.00 to +0.13 | 22                 | +0.07            | +0.06             | no                    |
| Composite (strength rank) | 10 sessions | +0.00 | -0.08 to +0.09 | 11                 | +0.02            | -0.01             | no                    |
| Trend                     | 10 sessions | +0.01 | -0.11 to +0.15 | 11                 | +0.08            | -0.02             | no                    |
| Flow                      | 10 sessions | +0.02 | -0.06 to +0.10 | 11                 | -0.04            | +0.05             | yes (market exposure) |
| Rank v2 (shadow)          | 10 sessions | +0.07 | -0.02 to +0.17 | 10                 | +0.14            | +0.03             | no                    |

_Rank v2 was designed on this same history, so its row above is in-sample. Out of sample (sessions after 2026-12-22, 5-session IC): none resolved yet; the promotion rule needs 30+ with a positive average._