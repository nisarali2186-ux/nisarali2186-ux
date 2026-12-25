"""Part A: simulation with known dependence. Usage: python exp_sim.py <cache folder>. Writes thr_sim.pkl."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd, thr
C = sys.argv[1]; G, H, RHO, R = 60, 120, 0.2, 2000; t0 = time.time(); rows = []
for tau in (0, 5, 20, 60, 180):
    rng = np.random.default_rng(tau); phi = np.exp(-1 / tau) if tau else 0; L = 480 + 10 + H; mc = np.repeat(np.arange(L), G)
    for r in range(R):
        z = np.empty(L); e = rng.standard_normal(L); z[0] = e[0]
        for i in range(1, L): z[i] = phi * z[i - 1] + np.sqrt(1 - phi ** 2) * e[i]
        rho = RHO if tau else 0
        s = np.sqrt(rho) * np.repeat(z, G) + np.sqrt(1 - rho) * rng.standard_normal(L * G); te = s[-H * G:]
        for T in (15, 30, 60, 120, 240, 480):
            a0 = (480 - T) * G; c = s[a0:480 * G]
            for k, th in thr.thresholds(c, mc[:T * G], T, .05, .1, H, H * G).items(): rows.append((tau, T, k, (te > th).mean()))
    print(tau, round(time.time() - t0), "s", flush=True)
pd.DataFrame(rows, columns=["tau", "T", "rule", "fpr"]).to_pickle(f"{C}/thr_sim.pkl"); print("done")
