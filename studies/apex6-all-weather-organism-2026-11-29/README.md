# Study 8 — APEX-6 All-Weather Bioelectric Organism (GPU Passes #6–#16, Nov 29, 2026)

> **Not trading advice.** All GPU discovery passes and shadow results below are **paper** or **live-L2 shadow** (zero-lookahead chronological splits on recorded 15m/1H market tapes). Red/killed strategies are published right alongside survivors.

## Research Question
Can a **6-cell, priority-ranked all-weather organism** governed by **bioelectric self-healing auto-sleep** (`W=12, avg < -3.0¢ -> 6H sleep`), **Two-Layer Pure-Spot survival exits**, and a **Whale-Sweep Maker Veto** outperform single-strategy bots across untouched chronological out-of-sample data — **even after extreme `+2¢/sh` slippage torture**?

## Dataset & Strict Zero-Lookahead Protocol
- **Primary 15m Tape:** `2,212` settled 15m crypto up/down rounds at 3-second tick resolution (`300 ticks/round × 14 L2 + spot + futures flow features`).
- **Chronological Split:** `50% Train` (`0..1105`) / `25% Validation` (`1106..1658`) / `25% Untouched OOS` (`1659..2211`), plus **14-day 4-fold chronological walk-forward**.
- **Execution Modeling:** Exact Polymarket US quadratic taker fee (`6.95% × p × (1 - p)`) and **strict C1 passive maker fill rule** (`future_ask <= limit_px` — zero instant touch-fill mirages).
- **1H & Multi-Coin Extensions:** `610` full 1-hour BTC rounds (`27` days of 1-minute spot + Hyperliquid/OKX/Binance/Deribit flow), `135` synchronized 7-coin rounds (`BTC/ETH/SOL/XRP/DOGE/BNB/ZEC`), and `11,376` matched Polymarket sharp-wallet fills (`64` wallets).

## The 6-Cell APEX-6 All-Weather Architecture (+ Cell #7 Shadow Candidate)

| Priority | Cell Name | Execution | Target Weather / Microstructure Footprint | OOS Stress Proof |
|---|---|---|---|---|
| **1** | **Asia Smooth (`M2`)** | `0%` Maker (C1) | Overnight UTC `20–07` smooth laminar drift (`\|er60\| >= 0.58`, `35–60¢`) | `t = +3.11` OOS |
| **2** | **Wild Smooth (`M3`)** | `0%` Maker (C1) | High-volatility directional push after wild chop (`55–78¢`, `\|er60\| >= 0.52`) | `72.5% WR`, `+10.48¢/sh` after `+2¢` slip (`t = +2.40`) |
| **3** | **Anti-Bot Wall Fade (`M4`)** | `0%` Maker (C1) | Aggressive bots exhausting into opposing orderbook wall (`\|streak\| >= 3`, `wall >= 0.60`) | `62.0% WR`, `+15.48¢/sh` after `+2¢` slip (`t = +2.38`) |
| **4** | **Calm Core (`M1`)** | `0%` Maker (C1) | Post-chop calm drift (`vol60 <= 16bp`, `\|er60\| >= 0.58`, price-capped `35–60¢`) | Pass #9 cap beat `18–78¢` in TR & OOS |
| **5** | **Spring Coil (`M5`)** | `0%` Maker (C1) | Compressed low-vol coil (`maxVol <= 10bp`) snapping into `\|er60\| >= 0.60` (`40–75¢`) | `64.0% WR` OOS (`n = 111`) |
| **6** | **Flow-Lag Sniper (`T1`)** | Taker Limit | Synchronized spot/perp flow surge ahead of binary contract repricing (`35–52¢`, `BF >= ask + 6¢`) | `t = +2.48` OOS after `+2¢` slip |
| *Shadow #7* | **House Bot · Double Agent (`P14`)** | `$0` Shadow | Flips spoofed walls (`+6.8¢` OOS) & fades unbacked `+5¢` retail FOMO quote skew (`+3.64¢` OOS, `n=421`) | Validating in `$0` live-L2 shadow before cash |

## Key Quantitative Benchmarks (Passes #6–#16)

| Benchmark | Result | Label |
|---|---|---|
| **APEX-6 Untouched OOS (Clean)** | `n = 275` · `65.8% WR` · **`+12.75¢/sh` (`+3,507¢`)** · **`t = +4.76` (`4.76σ`)** | paper (strict chronological OOS) |
| **APEX-6 Untouched OOS (`+2¢/sh` Torture)** | `n = 261` · `65.9% WR` · **`+11.01¢/sh`** · **`t = +4.02` (`4.02σ`)** | paper (`+2¢` slippage penalty) |
| **14-Day 4-Fold Walk-Forward** | **4/4 unseen folds positive** (`n = 486`, `+4.66¢/sh`, `t = +2.34`) | paper (walk-forward baseline) |
| **Bioelectric Self-Healing (`W=12 < -3.0¢ -> 6H sleep`)** | `54/100` parameter neighborhood plateau beat static baseline on both `+2¢` OOS `t` and MaxDD (**`-36%` to `-50%` DD**) | paper (Pass #8–#9) |
| **Two-Layer Pure-Spot Survival Exit** (`L1 >=150s: 72% spot-giveback`; `L2 >=45s: bid>=90¢ & spot<=0bp`) | **`+2.53¢/sh` OOS lift over Hold-to-Bell** (`t = +2.62`, `64` rug-pulls saved; **`0/300`** close-strike gamma add-ons beat it) | paper (Pass #7, #10, #12) |
| **10,000-Path Block-Bootstrap Monte Carlo (`8%` Dynamic Fractional Equity, `$50` Hard Floor)** | **`92.4%` winning-week rate** (`88.7%` under `+2¢` torture); vault lockout risk cut **`35.1% -> 7.6%`** | simulation (Pass #10) |
| **Whale-Sweep Maker Veto (Pass #16)** | Passive Makers lost **`-16.57¢/sh` (`33.3% WR`)** during Whale Shocks vs `+4.96¢/sh` (`t=+2.18`) quiet; vetoing Makers on shocks lifted OOS `t = +2.06 -> +2.19` | paper (Pass #16) |
| **APEX-1H All-Weather 1-Hour Sister (`610` full hours)** | Train `61.0% WR (+7.35¢, t=+2.50)` -> OOS **`58.7% WR (+5.48¢, +914¢)`** (`+3.48¢` after `+2¢` slip); OKX `:00–:15` flow + 1H Streak-Drought | paper -> `$0` live-L2 shadow (Pass #14, #16) |
| **Kalshi 7-Coin Sync (Pass #13, `135` rounds)** | Only **2 Train+OOS survivors**: `DOGE` Flow-Lag Maker (`+14.64¢` OOS, `n=28`) & `SOL` Smooth-Flow Maker (`+10.57¢` OOS, `n=28`) | paper (small `n`, validating) |

## The Honest Graveyard (Red Results Killed at `$0` Before Risking Cash)

| Strategy Tested | Honest OOS Result | Verdict |
|---|---|---|
| Static `LOCK80` / `LOCK85` Take-Profit Caps | `-1.12¢/sh` & `-1.51¢/sh` vs Hold-to-Bell (`~492` false early exits) | **KILLED** |
| 5m Tanto Micro-Scalper (`17` variants) | `17/17` negative OOS (spread + fee drag dominates at 5m) | **KILLED** |
| 5m Underdog Sniper | `9.8%` clean OOS WR after fixing settlement-label inversion | **KILLED** |
| 15m Underdog Snapback (`18–44¢`, `5` variants) | `-0.70¢` to `-8.76¢/sh` OOS | **KILLED** |
| Ghost-Price Stale-MM Lag | `-9.0¢/sh` OOS once venue MMs sped up quoting | **KILLED** |
| Close-Strike Gamma Dip-Buying (`7` variants) | `-1.7¢` to `-10.7¢/sh` OOS (coin-flip pin chop) | **KILLED** |
| Following House Quote-Shading (`+5¢` over BF + Wall) | `-6.86¢` TR / `-7.86¢` VAL (`t=-3.91`) / `-3.10¢` OOS (House is taxing FOMO, not predicting) | **KILLED** |
| Blindly Copying Polymarket Sharp Wallets (`11,376` fills, `13–17s` lag) | `-0.75¢` to `-6.23¢/sh` OOS at realistic Polymarket US ask (`n=752`) | **KILLED** |
| Blind Martingale Averaging Down (`-10¢` dip add) | MaxDD exploded **`+65%`** under `+2¢` torture (`571¢ -> 944¢`); OOS `t` collapsed `1.00 -> 0.62` | **KILLED** |
| Mid-Trade Opposite-Side Hedge Box / Partial Sell (`75¢/82¢`) | Cut OOS profit by `20%–49%` (`-0.51¢/sh` under `+2¢` slip) | **KILLED** |
| Fantasy `0ms` Cross-Venue Maker Shadow (`$1,072` mirage) | `0` trades survived `2s` L2 queue check | **CAUGHT & KILLED** |
