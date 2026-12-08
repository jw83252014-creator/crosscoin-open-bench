# Zero-to-Sigma (`0Σ`) — Silicon-Chip System Architecture (Mermaid)
*Full hardware + software microchip schematic: from 9-exchange feeds to Apple M6, Colab A100, Shadow Battle Arena, Live Execution, and iPhone/Moto G edge control.*

```mermaid
flowchart TB
    subgraph SILICON_DIE["⚡ ZERO-TO-SIGMA (0Σ) — AUTONOMOUS QUANT MICROCHIP ARCHITECTURE ⚡"]
        direction TB

        subgraph BUS_IO["[I/O PINS] 9-EXCHANGE & L2 DATA BUS"]
            EX9["9-Exchange Spot/Perp Bus\n(Binance · Coinbase · Bybit · Hyperliquid)"]
            POLY_WS["Polymarket US WS Sidecar\n(:8799 · ~31ms L2 Quotes)"]
            KALSHI_WS["Kalshi v2 L2 Feed\n(Crypto Alts + Daytime KXINXU S&P)"]
        end

        subgraph COMPUTE_CORES["[COMPUTE CORES] HYBRID SILICON ENGINE"]
            M6["Apple M6 Mac mini (16GB)\n24/7 Host · 0.0 CU Local Sweeps · 5+ GB L2 Archive"]
            A100["Google Colab GPU Cluster\n(1,027.74 CU · A100/L4/H100 via colab CLI)"]
            COUNCIL["Brain Council Core\n(Morpho CTO · Fable 5.2 · Astra · Grok · Gemini)"]
        end

        subgraph ARENA["[SHADOW ALU] BATTLE ARENA & RISK GATES"]
            SHAD["$0 Shadow Twins\n(v1 Benchmark · v2 5m/15m · ETH/XRP/SOL Stat-Arb)"]
            FLINCH["Flinch Shield Gate\n(0.815 AUROC Toxic-Flow Veto)"]
            MACRO["Macro & Ruin Guard\n(FOMC/CPI Blackouts · -$12 CB · 50k MC Ruin Check)"]
            ALLOC["Meta-Allocator\n(Thompson Sleeve Rotation · +30s Markout TCA)"]
        end

        subgraph EXEC_CORE["[LIVE EXECUTION CORE] REAL-CASH OUTPUT"]
            EDGE8["EDGE8 LIVE ($2 Flat 0% POST_ONLY Maker)\nBTC · ETH · XRP (SOL Paused -> Training)\nHARD_TP_95 · SKIP_MANUAL_SHIELD"]
            WINGS["Angel Wings 5m Guard\n(Manual 5m Trail 85c/90c)"]
            VA["Future Pin: Virginia us-east-1 VPS\n(Sub-5ms Execution Upgrade)"]
        end

        subgraph EDGE_DEVICES["[CEO EDGE TERMINALS]"]
            IPHONE["Jeff's iPhone\n(iMessage Voice/Text · Phone CEO Deck :8789 · TZU UI :8795)"]
            MOTOG["Moto G / Drawer Android Edge\n(Termux + Tailscale Sensor/Monitor Node)"]
            GITHUB["Open Bench + Private Vault\n(crosscoin-open-bench · Private GitHub · 30TB GDrive)"]
        end

        EX9 --> M6
        POLY_WS --> M6
        KALSHI_WS --> M6
        M6 <--> A100
        M6 <--> COUNCIL
        M6 --> SHAD
        SHAD --> ALLOC
        FLINCH --> EDGE8
        MACRO --> EDGE8
        ALLOC --> EDGE8
        POLY_WS --> WINGS
        EDGE8 -.-> VA
        EDGE8 --> IPHONE
        M6 --> IPHONE
        M6 --> MOTOG
        M6 --> GITHUB
    end

    style SILICON_DIE fill:#0B0F17,stroke:#FF6A00,stroke-width:3px,color:#F8FAFC
    style BUS_IO fill:#111827,stroke:#38BDF8,stroke-width:2px,color:#E2E8F0
    style COMPUTE_CORES fill:#111827,stroke:#FF6A00,stroke-width:2px,color:#E2E8F0
    style ARENA fill:#111827,stroke:#F59E0B,stroke-width:2px,color:#E2E8F0
    style EXEC_CORE fill:#06281E,stroke:#10B981,stroke-width:2px,color:#ECFDF5
    style EDGE_DEVICES fill:#111827,stroke:#A855F7,stroke-width:2px,color:#E2E8F0
```
