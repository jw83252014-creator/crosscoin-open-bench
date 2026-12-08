import json, math, os
import numpy as np

DIR = "/Users/rentamac/work/from-thinkpad/paper-desk/data/sol_research"
COINS = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "XRPUSDT"]

def load_close(sym):
    raw = json.load(open(os.path.join(DIR, f"{sym}_1m_60d.json")))
    ts = np.array([int(r[0]) // 1000 for r in raw], dtype=np.int64)
    op = np.array([float(r[1]) for r in raw], dtype=np.float64)
    cl = np.array([float(r[4]) for r in raw], dtype=np.float64)
    return ts, op, cl

def norm_cdf(x):
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))

data = {c: load_close(c) for c in COINS}

print("=== 1. 60-DAY 1m & 15m VOLATILITY / FAT-TAIL COMPARISON ===")
vol_stats = {}
for c in COINS:
    ts, op, cl = data[c]
    r1m = np.diff(np.log(cl))
    sig1m = float(np.std(r1m))
    kurt = float(np.mean(((r1m - np.mean(r1m)) / sig1m) ** 4))
    p_gt3 = float(np.mean(np.abs(r1m) > 3 * sig1m)) * 100
    vol_stats[c] = {"sig1m_bps": round(sig1m * 1e4, 2), "sig15m_bps": round(sig1m * math.sqrt(15) * 1e4, 2), "kurtosis": round(kurt, 2), "tail_gt3s_pct": round(p_gt3, 3)}
    print(f"{c}: 1m_vol={vol_stats[c]['sig1m_bps']}bp | 15m_vol={vol_stats[c]['sig15m_bps']}bp | kurtosis={vol_stats[c]['kurtosis']} | >3sig={vol_stats[c]['tail_gt3s_pct']}%")

# 2. Build 15m windows (align on 900s boundaries)
# Split strictly: first 40 days TRAIN, last 20 days UNSEEN OOS
ts_s, op_s, cl_s = data["SOLUSDT"]
ts_b, op_b, cl_b = data["BTCUSDT"]
assert len(ts_s) == len(ts_b)

# Map timestamp -> index
idx_s = {int(t): i for i, t in enumerate(ts_s)}
win_starts = [int(t) for t in ts_s if t % 900 == 0 and (t + 840) in idx_s]
split_idx = int(len(win_starts) * (40.0 / 60.0))
train_wins = win_starts[:split_idx]
oos_wins = win_starts[split_idx:]
print(f"\n=== 2. 15m WINDOWS: total={len(win_starts)} | TRAIN={len(train_wins)} (40d) | OOS={len(oos_wins)} (20d) ===")

# Compute rolling 60m realized vol for SOL & BTC (strictly causal!)
sol_r1 = np.zeros(len(cl_s))
sol_r1[1:] = np.diff(np.log(cl_s))
btc_r1 = np.zeros(len(cl_b))
btc_r1[1:] = np.diff(np.log(cl_b))

def rolling_vol(r, w=60):
    cs = np.cumsum(r ** 2)
    out = np.full(len(r), np.nan)
    out[w:] = np.sqrt(np.maximum((cs[w:] - cs[:-w]) / w, 1e-12))
    return out

sol_rv60 = rolling_vol(sol_r1, 60)
btc_rv60 = rolling_vol(btc_r1, 60)

# Sample checkpoints inside each 15m window (t_elapsed = 3, 6, 9, 12 min -> t_left = 12, 9, 6, 3 min)
def collect_samples(wins):
    rows = []
    for ws in wins:
        i0 = idx_s[ws]
        i_end = idx_s[ws + 840]
        strike = op_s[i0]
        y_up = 1 if cl_s[i_end] >= strike else 0
        btc_strike = op_b[i0]
        for el in (3, 6, 9, 12):
            ic = i0 + el - 1
            t_left = 15 - el
            if math.isnan(sol_rv60[ic]) or math.isnan(btc_rv60[ic]):
                continue
            d_sol = math.log(cl_s[ic] / strike)
            d_btc = math.log(cl_b[ic] / btc_strike)
            # What BTC-scaled Gaussian model predicts (using BTC vol scale vs SOL own vol)
            z_btc_vol = d_sol / (btc_rv60[ic] * math.sqrt(t_left))
            p_btc_vol = norm_cdf(z_btc_vol)
            z_sol_vol = d_sol / (sol_rv60[ic] * math.sqrt(t_left))
            p_sol_vol = norm_cdf(z_sol_vol)
            rows.append((z_sol_vol, p_btc_vol, p_sol_vol, d_sol, d_btc, t_left, y_up))
    return rows

tr = collect_samples(train_wins)
te = collect_samples(oos_wins)

# Fit a simple 1-parameter scale + temperature calibration for SOL on TRAIN (minimizing Brier score)
# p_cal(z) = sigmoid(a * z)
def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-np.clip(x, -20, 20)))

tr_z = np.array([r[0] for r in tr])
tr_y = np.array([r[6] for r in tr])
te_z = np.array([r[0] for r in te])
te_y = np.array([r[6] for r in te])
te_p_btc = np.array([r[1] for r in te])
te_p_sol = np.array([r[2] for r in te])

best_a, best_brier = 1.0, 999.0
for a in np.linspace(0.5, 2.5, 201):
    p = sigmoid(a * tr_z)
    b = float(np.mean((p - tr_y) ** 2))
    if b < best_brier:
        best_brier, best_a = b, float(a)

te_p_cal = sigmoid(best_a * te_z)

print(f"\n=== 3. OUT-OF-SAMPLE (UNSEEN 20 DAYS, n={len(te)}) BRIER SCORE & BUCKET CALIBRATION ===")
print(f"BTC-Vol Gaussian Brier: {np.mean((te_p_btc - te_y)**2):.5f}")
print(f"SOL-Vol Gaussian Brier: {np.mean((te_p_sol - te_y)**2):.5f}")
print(f"SOL-Calibrated (a={best_a:.2f}) Brier: {np.mean((te_p_cal - te_y)**2):.5f}")

for name, preds in [("BTC-Vol-Model (OLD)", te_p_btc), ("SOL-Calibrated (NEW)", te_p_cal)]:
    print(f"\n  [{name}] Predicted vs Actual Win Rate (OOS):")
    for lo, hi in [(0.30, 0.40), (0.40, 0.50), (0.50, 0.60), (0.60, 0.70)]:
        m = (preds >= lo) & (preds < hi)
        if np.sum(m) > 0:
            mp = float(np.mean(preds[m])) * 100
            my = float(np.mean(te_y[m])) * 100
            print(f"    {int(lo*100)}-{int(hi*100)}c: n={int(np.sum(m)):4d} | pred={mp:5.1f}% | actual={my:5.1f}% | error={my - mp:+5.1f}c")

# 4. Cross-Coin Stat-Arb Test: SOL vs BTC residual inside 15m window (OOS!)
# Fit beta on TRAIN
tr_ds = np.array([r[3] for r in tr])
tr_db = np.array([r[4] for r in tr])
beta = float(np.cov(tr_ds, tr_db)[0, 1] / np.var(tr_db))
te_ds = np.array([r[3] for r in te])
te_db = np.array([r[4] for r in te])
te_res = te_ds - beta * te_db
res_std = float(np.std(tr_ds - beta * tr_db))

print(f"\n=== 4. CROSS-COIN STAT-ARB (SOL vs BTC beta={beta:.2f}, OOS 20d) ===")
# When SOL is DOWN relative to strike (d_sol < 0) but BTC is UP (d_btc > 0) -> does SOL catch up to BTC?
m_lag_up = (te_ds < -0.0005) & (te_db > 0.0005)
m_lag_dn = (te_ds > 0.0005) & (te_db < -0.0005)
if np.sum(m_lag_up) > 0:
    print(f"  SOL lagging DOWN while BTC UP (n={int(np.sum(m_lag_up))}): SOL finishes UP {np.mean(te_y[m_lag_up])*100:.1f}% vs SOL-only pred {np.mean(te_p_cal[m_lag_up])*100:.1f}% (lift={ (np.mean(te_y[m_lag_up])-np.mean(te_p_cal[m_lag_up]))*100:+.1f}c)")
if np.sum(m_lag_dn) > 0:
    print(f"  SOL lagging UP while BTC DOWN (n={int(np.sum(m_lag_dn))}): SOL finishes DN {(1-np.mean(te_y[m_lag_dn]))*100:.1f}% vs SOL-only pred {(1-np.mean(te_p_cal[m_lag_dn]))*100:.1f}% (lift={ ((1-np.mean(te_y[m_lag_dn]))-(1-np.mean(te_p_cal[m_lag_dn])))*100:+.1f}c)")
