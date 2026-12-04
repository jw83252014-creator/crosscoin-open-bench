# Zero-to-Sigma (0Σ) — System Architecture & Logic Flowcharts

> **Plain-English Architecture Guide** for the Zero-to-Sigma prediction-market research and execution desk.
> Every diagram below uses GitHub-native Mermaid flowcharts so anyone can understand how data flows from live spot prices to regime gates, strategy bots, risk floors, and automated profit-protection guards — without needing to read raw code.
>
> *Note: This public document covers the high-level system design and decision logic. Private execution thresholds, account credentials, and live sizing parameters are kept out of this repository.*

---

## 1. End-to-End Desk Architecture

```mermaid
flowchart TD
    FEED["Live Spot & Orderbook Feed (Local WebSocket)"] --> PRE{"Pre-Flight & Health Gate"}
    PRE -->|"Stale Feed or Kill Switch"| HALT["Pause / Skip Tick"]
    PRE -->|"All Green"| ROUTER{"Timeframe & Regime Router"}

    ROUTER -->|"1-Hour Markets"| PB["1H Penny-Bell Squad (Passive Maker · Hold-to-Bell)"]
    ROUTER -->|"5-Minute Volatility"| GT["Green-Trap Short 5m (Crash-Day Fade)"]
    ROUTER -->|"5-Minute Reversals"| WR["1L Wick Reversal 5m (Regime-Gated Snapback)"]
    ROUTER -->|"Manual Trades"| AW["3-Layer Angel Wings Guard (Exit Protection Only)"]

    PB --> RISK{"Vault Floor & Circuit Breaker"}
    GT --> RISK
    WR --> RISK

    RISK -->|"Floor Breached or CB Locked"| HALT
    RISK -->|"Approved"| EXEC["Exchange Order Router + Fill Verification"]
    EXEC -->|"Confirmed Fill"| MANAGE["Active Position Manager"]
    MANAGE -->|"1H Squad"| BELL["Hold to Settlement Bell"]
    MANAGE -->|"5m Squad & Manual"| EXIT["3-Layer Angel Wings Profit Lock"]
    BELL --> LOG["Causal Ledger + Live Scorecard"]
    EXIT --> LOG
```

---

## 2. Plain-English Bot Roster

| Component | What It Does (Plain English) | Role |
|---|---|---|
| **1H Penny-Bell Squad** | Posts passive 0%-fee limit bids on 1-hour crypto binary markets when cross-coin consensus aligns, then holds all the way to the settlement bell instead of selling early. | Core 1H Accumulator |
| **Green-Trap Short 5m** | On red/crash days, waits for a sharp 5-minute green bounce that traps late buyers, then buys cheap contrarian `NO` shares aiming for a 3x–8x fade back below the bar open. | Asymmetric 5m Crash Bot |
| **1L Wick Reversal 5m** | Watches for overextended 5-minute candle wicks that snap back off their extreme — but automatically sits out after a shadow loss until the regime flips hot again (**1L Sit-Out**). | Regime-Gated 5m Reversal Bot |
| **3-Layer Angel Wings Guard** | Pure exit-protection guard (**never buys**). Watches open 5-minute trades 24/7 and automatically locks profits via three layers: Hard Take-Profit, Trailing Floor Lock, and Giveback Shield. | 24/7 Profit Protection |
| **Vault Floor & Circuit Breakers** | Hard safety rails that stop any bot from risking protected capital or trading through a losing streak, verified by an automated 6-point pre-flight check before every session. | Risk & Survival Layer |

---

## 3. Strategy Logic Flowcharts

### A. 1-Hour Penny-Bell (Hold-to-Bell)

```mermaid
flowchart LR
    A["1-Hour Market Active"] --> B{"Vault Floor & Coin CB Clear?"}
    B -->|"No"| X["Skip"]
    B -->|"Yes"| C["Check Cross-Coin Consensus & Entry Window"]
    C --> D["Post Passive 0%-Fee Limit Bid"]
    D --> E{"Filled Before Window Closes?"}
    E -->|"No"| F["Cancel Cleanly ($0 Cost)"]
    E -->|"Yes"| G["Hold to Settlement Bell ($1.00 or $0.00)"]
    G --> H["Record Result & Update CB"]
```

### B. Green-Trap Short 5m (Crash-Day Fade)

```mermaid
flowchart TD
    G1["Monitor 5m Bar Open & High"] --> G2{"Crash Regime + Sharp Green Spike?"}
    G2 -->|"No"| G1
    G2 -->|"Yes"| G3{"Contrarian NO Shares in Cheap Asymmetric Zone?"}
    G3 -->|"No"| G1
    G3 -->|"Yes"| G4{"Vault Floor & CB Clear?"}
    G4 -->|"Yes"| G5["Submit Fast-5m IOC Order + Verify Exchange Fill"]
    G5 -->|"Filled"| G6["Manage via 3-Layer Angel Wings or Bell Settlement"]
```

### C. 1L Wick Reversal 5m (Regime-Gated Snapback)

```mermaid
flowchart TD
    W1{"Shadow Regime Check: Did Last Trade Win?"} -->|"No (Cold Streak)"| W0["1L Sit-Out (Wait for Next Shadow Win)"]
    W1 -->|"Yes (Hot Regime)"| W2{"Sharp 5m Wick + Snapback Off Extreme?"}
    W2 -->|"No"| W0
    W2 -->|"Yes"| W3{"Underdog Ask in Target Zone + Floor Clear?"}
    W3 -->|"Yes"| W4["Submit Fast-5m IOC Order + Verify Exchange Fill"]
    W4 -->|"Filled"| W5["Manage via Hard TP / Giveback Shield or Bell"]
```

### D. 3-Layer Angel Wings Guard (Exit-Only Protection)

```mermaid
flowchart TD
    AW1["Track Open 5m Position & Live Peak Bid"] --> L1{"Layer 1: Bid Hits Hard Take-Profit?"}
    L1 -->|"Yes"| SELL["Submit IOC Exit + Verify Fill Receipt"]
    L1 -->|"No"| L2{"Layer 2: Armed Above Lock Floor & Retraced?"}
    L2 -->|"Yes"| SELL
    L2 -->|"No"| L3{"Layer 3: Armed at Mid-Peak & Pulled Back?"}
    L3 -->|"Yes"| SELL
    L3 -->|"No"| AW1
    SELL --> CHK{"Exchange Confirms Fill?"}
    CHK -->|"Yes"| DONE["Position Closed & Profit Locked"]
    CHK -->|"No (Fast Book)"| AW1
```

---

## 4. Scientific Discipline (Shadow -> Kill/Bench -> Micro-Live)

Every strategy starts as a **$0-risk causal Live-L2 shadow tracker** running locally on a single Mac mini. Hypotheses that fail out-of-sample or bleed in real orderbook spread are publicly logged on our [Kill & Bench Register](https://jw83252014-creator.github.io/crosscoin-open-bench/scorecard.html) rather than hidden. Only strategies that survive causal L2 validation graduate to micro-live execution behind the Vault Floor and 3-Layer Angel Wings guard.
