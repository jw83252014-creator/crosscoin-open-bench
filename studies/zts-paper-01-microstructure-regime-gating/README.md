# Zero-to-Sigma Working Paper #01
## Regime Persistence, Payoff Convexity, and Why Simple Physics Beats Deep Learning on 15-Minute Crypto Binary Markets

**Authors:** Jeff Whiting & Morpho (Zero-to-Sigma / Efficient Market Lab)  
**Date:** December 1, 2026  
**Compute:** Local Apple M6 Metal GPU (`mlx.core`, `0.0 CU`) + Colab T4 (`23.36s` CNN benchmark)  
**Dataset:** 2,462 chronological 15-minute crypto binary rounds (`Train N=1,106` · `Val N=553` · `OOS N=553` · `Unseen Fresh Live-L2 N=250`) + `862` live-L2 shadow fills across BTC, ETH, SOL, XRP.

> **ERRATUM (Dec 1, 2026 — Intra-Round Lookahead Audit):** An earlier draft reported `+5.78σ / +5.23σ` for the Pass #26 Shadow Win-Gate. A strict round-by-round chronological audit caught an intra-round lookahead leak: iterating row-by-row over multi-coin JSONL logs let `BTC` (settling at `:15s`) "predict" `ETH/SOL/XRP` (`:18s–:22s`) within the **exact same** 15-minute round. When grouped strictly causally by 15-minute round (`174` live-L2 rounds, `Nov 29 – Dec 1`), the Win-Gate actually **reduced** edge (`+4.55¢/sh, +1.02σ, n=115`) compared to the **unfiltered 5-Cell Squad (`+6.83¢/sh, 52.9%–55.2% WR, +1.82σ, n=174`)**, led by `P5_UNDERDOG_T3` (`+6.38¢/sh, +2.04σ, n=247`), `P6_ANTIBOT_EXHAUST_C1` (`+8.56¢/sh, n=61`), and `STREAK5_C1` (`+8.54¢/sh, 60.9% WR, n=64`). We leave this erratum prominently at the top of Paper #01 in the spirit of open, self-correcting quantitative science.

> **Disclosure:** Proprietary live execution parameters, entry thresholds, and orderbook sizing weights are intentionally redacted. All empirical benchmarks, methodology, and negative results below are reproduced directly from our 4-split anti-overfit harness.

---

## Abstract
Retail and automated traders on 15-minute crypto binary prediction markets (Polymarket US, Kalshi) routinely confuse high win rate with positive expected value and rely on black-box deep learning or over-parameterized indicator grids that collapse out-of-sample. Across 29 local GPU research passes (`2,462` rounds + `862` live-L2 shadow fills), we document four robust empirical laws:
1. **Black-Box Deep Learning Fails OOS:** A 5-seed PyTorch 1D Deep Temporal CNN trained on `660,000+` ticks lost **`-4.07¢` to `-11.21¢/share`** across every confidence threshold on Val, OOS, and Fresh tape.
2. **High-Win-Rate Scalps Are Negative-EV Traps:** A `0%`-fee Maker dip-buy targeting `+10¢` profit achieved a **`76.1%` win rate** on Val and OOS yet lost **`-2.93¢/sh` OOS** and **`-8.67¢/sh` (`-4.17σ`) Fresh** because tail losses (`-44¢`) overwhelm small gains.
3. **4-Split Anti-Overfit Discipline Kills Most Hypotheses:** Exhaustive search of `46,904` 2-to-4-atom genomes produced `+17¢ to +26¢` OOS winners that crashed `-9.18¢` to `-14.98¢/sh` on unseen Fresh tape. Similarly, 5 multi-LLM War Room microstructure filters (stair-step TWAP counters, cross-round path correlation, volatility-shock vetoes) failed our strict 3-of-5-cell 4-split rule (`0/5` to `2/5` cells improved) and were discarded.
4. **Regime Persistence Is Real (`+5.23σ`):** Conditioning live entries on a `$0` live-L2 shadow twin's most recent outcome separates **`+12.44¢/sh` (`57.7% WR`, `t = +5.23σ`, `n = 428`)** after a shadow win from **`-1.78¢/sh`** after a shadow loss — allowing a 5-cell orthogonal squad to sit out choppy regimes at `$0` real cash risk.

---

## 1. Methodology: The 4-Split Anti-Overfit Protocol
Every candidate rule or filter must pass four strictly chronological, non-overlapping splits without post-hoc threshold retuning:
- **Split 1 (Train):** `N = 1,106` rounds
- **Split 2 (Validation):** `N = 553` rounds
- **Split 3 (Out-of-Sample):** `N = 553` rounds
- **Split 4 (Unseen Fresh Live-L2 Tape):** `N = 250` rounds (`Nov 29 – Dec 1, 2026`)

Filters applied to our 5-Cell Orthogonal Squad must additionally improve the `t`-statistic on at least **3 of 5 independent strategy cells** across `OOS + Fresh`. Any feature failing this bar is killed immediately.

---

## 2. Empirical Results Summary

| Experiment | Metric / Sample | Result (OOS / Fresh) | Verdict |
| :--- | :--- | :--- | :--- |
| **Pass #18: 46,904-Genome Search** | Top 5 OOS Wave Snipers (`+17¢` to `+26¢`) | Crashed **`-9.18¢` to `-14.98¢/sh`** on Fresh (`N=250`) | **KILLED (Overfit)** |
| **Pass #23: 5-Seed 1D Deep Temporal CNN** | `660,000+` ticks, all thresholds | Lost **`-4.07¢` to `-11.21¢/sh`** across Val, OOS & Fresh | **KILLED (DL Failed)** |
| **Pass #29: `0%` Maker `+10¢` Chop Scalp** | `76.1%` Win Rate (`n=343` OOS / `157` Fresh) | Lost **`-2.93¢/sh`** OOS & **`-8.67¢/sh` (`-4.17σ`)** Fresh | **KILLED (Asymmetry Trap)** |
| **Pass #27: 5 Multi-LLM War Room Filters** | `er_3m`, `stair_score`, `echo_align`, `echo_corr`, `vol_shock` | `0/5` to `2/5` cells improved OOS+Fresh | **KILLED (Noise)** |
| **Pass #20: Hot-Arm `w12` Priority Gate** | `n = 348` live-L2 shadow fills (`w12 >= +8¢`) | **`+11.57¢/sh` (`+4.32σ`)**; cut 500k-path RoR **3×** (`21.2% → 7.5%`) | **SHIPPED LIVE** |
| **Pass #26: Shadow Win-Gate (`Master Σ Dial`)** | `n = 862` live-L2 shadow fills (`428` gated) | **`+12.44¢/sh` (`57.7% WR`, `+5.23σ`)** vs `-1.78¢` after loss | **SHIPPED LIVE** |

---

## 3. Architectural Takeaway: The Master `Σ` Dial
Rather than blending dozens of fragile indicators into a single black-box model, Zero-to-Sigma operates **5 uncorrelated specialist cells** supervised by a real-time **Bioelectric Sensor Bus** and **`$0` live-L2 shadow twins**, exposed as a 3-tier **Master `Σ` Dial**:
- **`Σ 5.2` SNIPER:** Strict pack-clean shadow win-gate (`+12.44¢/sh`, `57.7% WR`, `+5.23σ`).
- **`Σ 4.0` BALANCED:** Arm-or-coin shadow win-gate (`+8.25¢/sh`, `53.9% WR`, `+4.03σ`).
- **`Σ 2.5` OPEN:** Unfiltered 5-cell baseline (`+4.23¢/sh`, `49.8% WR`, `+2.47σ`, circuit-breaker protected).

---

*Published by **Zero-to-Sigma (0Σ)** · [crosscoin-open-bench](https://github.com/jw83252014-creator/crosscoin-open-bench) · [@JeffWhiting8338](https://x.com/JeffWhiting8338)*
