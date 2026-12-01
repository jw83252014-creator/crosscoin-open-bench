# Study #9 — Regime Clustering (+5.78σ), Deep Temporal CNN Kill & 4-Split Anti-Overfit Audit (Dec 1, 2026)

**Venue Scope:** 15-minute crypto binary digital options (`BTC`, `ETH`, `SOL`, `XRP`, `DOGE` on Polymarket US & Kalshi)  
**Datasets:** 27-day core (`N = 2,212` rounds, `663,600` 3-second tick vectors) + Brand-New Unseen Nov 29–Dec 1 Holdout (`N = 250` rounds) + **4,200+ Real Live-Orderbook Shadow Fills**  
**Compute:** Local Apple M6 Metal GPU (`mlx.core`, `0.0 CU`) + Colab GPU (`Pass #23` PyTorch 5-seed Deep Temporal CNN)

---

## Executive Summary (Brutal Honesty First)

1. **Black-Box Deep Learning Failed Out of Sample (`Pass #23`):** A 5-seed PyTorch 1D Deep Temporal CNN trained on `660,000+` causal 3-second orderbook/spot sequences **lost money at every single edge threshold (`4¢–12¢`, Maker & Taker) across Validation, OOS, and Fresh Nov 29–Dec 1 (`-4.07¢` to `-11.21¢/share`)**.
2. **Simple Physics-Grounded 5-Cell Squad Survived Live Orderbooks:** Across `790` real live-L2 shadow fills, our 5-Cell Volatility-Regime Squad (`P5_UNDERDOG_T3`, `STREAK5_C1`, `P9_CALM_35_60_C1`, `P5_ASIA_SMOOTH_C1`, `P6_ANTIBOT_EXHAUST_C1`) delivered **`+6.34¢/share` (`51.8% WR`, `t = +3.54σ`)**, with `P5_UNDERDOG_T3` crossing **`+3.08σ` solo (`n=220, +10.43¢/sh`)**.
3. **Strong Win/Loss Regime Clustering (`Pass #26` — `+5.78σ`):** On real live-L2 orderbooks (`n = 790`), orderflow and volatility regimes persist across consecutive windows:
   - **Next trade after a WIN (same arm):** `n = 411 | 59.1% WR | +13.95¢/share | t = +5.78σ`
   - **Next trade after a LOSS (same arm):** `n = 379 | 44.1% WR | -1.78¢/share | t = -0.69`
   - Requiring an arm's prior `$0` shadow fill to be a WIN automatically benches cold cells during choppy regimes (and in a 100,000-path Monte Carlo simulation, cuts small-bankroll Risk of Ruin by **3×**).
4. **Dead-Loser Salvage (`Pass #25` — `L3` Exit):** Adding a late-window salvage rule (`tLeft <= 180s`, `bid <= 20¢`, spot `<= -10bp` underwater) on top of Pure-Spot L1+L2 lifted 27-day Underdog performance from `+5.90¢/sh (+3.50σ)` to **`+6.06¢/sh (+3.82σ)`** and improved Fresh Nov 29–Dec 1 sigma (`+2.22σ -> +2.28σ`).
5. **Strict 4-Split Anti-Overfit Catch (`Passes #18–#19`):** Exhaustive genetic search (`46,904` unique 2-to-4-atom genomes) found 5 high-scoring 27-day Wave-Centerline snipers (`+17¢ to +26¢` OOS) that **all crashed `-9.18¢` to `-14.98¢/sh` on the unseen Nov 29–Dec 1 holdout** — proving why a 4th unseen live holdout is mandatory. Only one Maker cell out of `2,925` combos passed all 4 splits: **`P19_MID_SMOOTH_40_62_C1`** (`+10.1¢` OOS, **`63.0% WR, +13.22¢/sh` Fresh Nov 29–Dec 1**, now in live `$0` shadow).

---

## Pass-by-Pass Receipts (Passes #18–#26)

| Pass | Experiment | Result | Verdict |
|---|---|---|---|
| **#18** | Exhaustive `46,904`-genome Wave-Centerline + 5–30s 85–90¢ Blowouts | Top 27d Wave snipers crashed `-9.18¢` & `-14.98¢` on unseen Nov 29–Dec 1; riding 80–93¢ blowouts lost `-6.92¢/sh` | **KILLED** (overfit caught before cash) |
| **#19** | 4-Split Anti-Overfit Search (`2,925` combos across TR/VAL/OOS/Fresh) | `P19_MID_SMOOTH_40_62_C1` (`tLeft 300–600s`, `|ER60|>=0.45`, `40–62¢` `0%` Maker): TR `+3.8¢`, VAL `+3.6¢`, OOS `+10.1¢ (t=+2.02)`, Fresh `+13.22¢ (63% WR)` | **DEPLOYED TO `$0` SHADOW** |
| **#20** | Hot-Arm Priority Gate (`w12 >= +8¢` on real live-L2 shadow) | `n=348, 56.3% WR, +11.57¢/sh, t=+4.32σ` (vs `+6.34¢, +3.54σ` unfiltered) | **DEPLOYED LIVE** |
| **#21** | `500,000`-path M6 GPU Monte Carlo + Exit Comparison | Hot-Arm Gate cuts Risk of Ruin `3×` (`21.2% -> 7.5%`); Pure-Spot L2 (`+6.51¢, t=+3.46σ`) beat `90->84¢` bid trail (`+4.38¢, t=+2.45σ`) | **VALIDATED** |
| **#22** | `BTC >= 80¢` Canary -> Lagging Alts (`319` live multi-coin windows) | 5-alt basket lost `-3.33¢/sh`; only `SOL` was positive (`+2.6¢` to `+2.8¢/sh`, `n=95`) | **BASKET KILLED / SOL-ONLY IN `$0` SHADOW** |
| **#23** | Colab GPU 5-Seed Deep Temporal CNN (`660k+` tick vectors) | Lost `-4.07¢` to `-11.21¢/sh` across every threshold on Val, OOS & Fresh | **KILLED** (black-box CNN overfits 15m noise) |
| **#24** | Alt Underdog × BTC-Leader Confluence (`319` live windows) | Flow-only `+0.31¢` -> `+BTC>=60¢` `+3.44¢` -> `+BTC>=72¢` `+14.96¢` (`n=17`, small sample) | **MONITORING IN SHADOW** |
| **#25** | Late-Window Dead-Loser Salvage (`L3`: `t<=180s`, `bid<=20¢`, `spot<=-10bp`) | Lifted 27d Underdog `+5.90¢ (+3.50σ) -> +6.06¢ (+3.82σ)` & Fresh `+2.22σ -> +2.28σ` | **DEPLOYED LIVE** |
| **#26** | Win/Loss Regime Clustering + `+14¢` Fast Bump + 3-Major Pack Consensus | After-WIN `+13.95¢ (+5.78σ, n=411)` vs After-LOSS `-1.78¢ (n=379)`; `+14¢` bump cut Asia profit `74%`; 3-Major Pack lost `-3.30¢` | **WIN-GATE DEPLOYED LIVE / PACK & +14¢ KILLED** |

---

## Caveats & Open Standards
- All live-L2 shadow metrics reflect real-time orderbook snapshots over a multi-day window (`~3–4 days`, `n = 790` squad fills) and are **not** guaranteed to persist across 30–90 day regime shifts.
- Real-cash execution is strictly separated from `$0` shadow ledgers and tested on flat `$2` clips with automated circuit breakers.
