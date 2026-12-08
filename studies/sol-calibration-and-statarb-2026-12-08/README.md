# Study #08 (Dec 8, 2026): Cross-Coin Statistical Arbitrage, SOL Calibration & Plain-English Guide for AI Bot Builders

> **Public Hub:** [Zero-to-Sigma (`0Σ`) Open Bench](https://jw83252014-creator.github.io/crosscoin-open-bench/)  
> **Receipts > Hype:** Every number below is strictly out-of-sample (trained on Days 1–40, tested on unseen Days 41–60) or real-cash live fills on Polymarket US.

---

## 1. Statistical Arbitrage in Everyday English (For Anyone Building Bots with Gemini Neon, Claude, or Codex)

If you are using an AI coding agent to build prediction-market or crypto bots, stop trying to guess whether Bitcoin is going up or down tomorrow.

The #1 way Wall Street market makers and quant hedge funds make consistent money is **statistical arbitrage + 0%-fee fair-value Maker quoting**:

- **Think of Bitcoin and Solana like two dogs on a leash.** Most of the time they walk in the same direction (`β ≈ 1.19`).
- When Bitcoin pulls ahead and Solana temporarily lags behind inside a 15-minute window, **the leash pulls Solana back toward Bitcoin** far more often than Solana's own price alone predicts.
- Instead of paying taker fees to chase breakouts, a Maker bot calculates the **true statistical odds** (using multi-exchange spot prices, per-coin volatility, and cross-coin lead-lag) and posts **0%-fee passive limit orders (`POST_ONLY`)** only when the market is mispriced by a clear margin (e.g., `>= 8¢` edge).

---

## 2. What Data AI Bot Builders Actually Need to Collect
If you want your AI agent (Gemini Neon, Claude, Codex, etc.) to build something real instead of curve-fitted noise, feed it these 4 raw data streams:

1. **Multi-Coin 1-Minute & 1-Second Spot/Perp Candles:** At least 30–60 days across correlated pairs (`BTC`, `ETH`, `SOL`, `XRP`) so you can measure true realized volatility, tail kurtosis, and cross-coin beta (`β`).
2. **Live L2 Orderbook Quotes (Bid/Ask Depth, Not Mid-Price):** Prediction markets live and die by real bid/ask spreads and queue priority. Backtesting on mid-prices is fantasy.
3. **Perpetual Funding Rates & Liquidation Flow:** Tells your bot when a move is crowded leverage vs organic spot demand.
4. **Live Fill & Cancel Latency Logs:** Track how often resting Maker orders get picked off by faster toxic flow (`+30s` markouts).

### 3 Non-Negotiable Rules for Your AI Agent
1. **Never share one volatility brain across different coins.** (See our live SOL bug below!)
2. **Strictly causal out-of-sample splits.** Fit parameters ONLY on past days; evaluate ONLY on unseen future days.
3. **Log every live trade honestly — especially what broke.**

---

## 3. Live Receipt (Dec 7–8, 2026): The Day-1 SOL Divergence
- **Venue:** Polymarket US 15m Crypto (`$2.00` flat clips, `0%`-fee `POST_ONLY` Maker, `17h`, `n=123` settled fills)
- **BTC + ETH + XRP:** **`+$27.83`** (`BTC +$7.73`, `ETH +$8.60`, `XRP +$11.50`)
- **SOL:** **`-$15.07`** (net **`+$12.76`** combined)
- **Root Cause Caught Live:** Our Fair-Price Brain was calibrated on BTC's slower moves. On cheap `30–39¢` SOL tickets, it over-estimated fair odds and went `2W–11L` (`-$12.10`).
- **Action Taken:** Paused `SOL` live (`BTC/ETH/XRP` continue running) while training a dedicated SOL model.

![Day-1 Live Forensic Log: SOL Divergence](./zts_live_x_chart_dec08_v2.png)

---

## 4. 60-Day Out-of-Sample Study (`345,604` 1-Minute Bars — Strictly Unseen Days 41–60)

Reproduce with [`sol_calibration_study.py`](./sol_calibration_study.py).

### A. Per-Coin 60-Day Volatility & Fat Tails
| Coin | 1m Vol | 15m Vol | Kurtosis | `>3σ` Tail Freq |
|---|---:|---:|---:|---:|
| **BTC** | 8.84 bp | 34.25 bp | 64.97 | 1.751% |
| **ETH** | 9.90 bp | 38.34 bp | 68.24 | 1.631% |
| **XRP** | 10.21 bp | 39.54 bp | 63.90 | 1.505% |
| **SOL** | **10.68 bp** | **41.38 bp** | **75.47** | 1.528% |

### B. SOL `30–40¢` Calibration Fix (Unseen 20 Days, `n=7,680`)
- **BTC-Vol Model (Old):** `30–40¢` predicted `35.0%` vs actual **`32.0%`** (**`-3.0¢` systematic over-pricing**)
- **Dedicated SOL-Calibrated Curve (`a=1.88`):** `30–40¢` predicted `34.9%` vs actual **`34.8%`** (**`-0.1¢` error**)

### C. Cross-Coin Statistical Arbitrage (`SOL` vs `BTC`, `β = 1.19`, Unseen 20 Days)
- **SOL lagging DOWN (`<-5bp`) while BTC is UP (`>+5bp`), `n=451`:** SOL finishes UP **`34.1%`** vs SOL-only model `25.7%` (**`+8.5¢` OOS lift**)
- **SOL lagging UP (`>+5bp`) while BTC is DOWN (`<-5bp`), `n=469`:** SOL finishes DOWN **`34.8%`** vs SOL-only model `24.8%` (**`+9.9¢` OOS lift**)

*Next mandatory check before SOL touches live cash again:* verify against live Polymarket L2 orderbook quotes whether the book already prices in BTC's pull on SOL or lags it.

---

## 5. Open Call to Builders & Quants
Building prediction-market or crypto bots with AI? **PRs, data ideas, feature suggestions, and honest critiques are welcome.** Open an issue or PR in [`crosscoin-open-bench`](https://github.com/jw83252014-creator/crosscoin-open-bench) — let's push open, receipt-backed microstructure research forward together.
