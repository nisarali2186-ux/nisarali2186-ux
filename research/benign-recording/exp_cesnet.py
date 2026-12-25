"""Part C: confirmation on CESNET-TimeSeries24 institutions. Usage: python exp_cesnet.py <cache folder>. Writes thr_cesnet.pkl."""
import sys, os, tarfile, time, warnings; warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd, thr
C = sys.argv[1]; D = 144; t0 = time.time(); out = []; info = []; rng = np.random.default_rng(7)
t = tarfile.open(f"{C}/institutions.tar.gz")
N = 40 * 7 * D
def score(df):
    X = np.full((N, 3), np.nan); i = df.id_time.values; k = i < N
    X[i[k]] = np.log1p(df.loc[k, ["n_flows", "n_packets", "n_bytes"]].values)
    X = X.reshape(-1, D, 3); S = np.full((X.shape[0], D), np.nan)
    for d in range(7, len(X)):                                   # only earlier days are used
        P = X[d - 7:d]; m = np.nanmedian(P, 0); mad = np.nanmedian(np.abs(P - m), 0)
        S[d] = np.nanmax(np.abs(X[d] - m) / np.maximum(mad, 0.05), 1)
    return S[7:].ravel()
for f in t:
    if "agg_10_minutes/" not in f.name or not f.name.endswith(".csv"): continue
    inst = int(os.path.basename(f.name)[:-4]); df = pd.read_csv(t.extractfile(f), usecols=["id_time", "n_flows", "n_packets", "n_bytes"])
    cov = (df.id_time < N).sum() / N; info.append((inst, cov))
    if cov < .95: continue
    s = score(df); ok = np.isfinite(s); hr = np.arange(len(s)) // 6; s, hr = s[ok], hr[ok]
    np.savez_compressed(f"{C}/ces_{inst}.npz", s=s.astype(np.float32), hr=hr)
    p = s[rng.permutation(len(s))]
    for tag, z in (("time", s), ("shuffle0", p)):
        for T in (1, 2, 4, 7, 14, 28):
            r = thr.evaluate(z, hr, [], (24 * T,), (.01, .05), H=168, gap=1, step=24 * T + 169)
            d = pd.DataFrame(r, columns=thr.COLS); d["variant"], d["inst"] = tag, inst; out.append(d)
    if len(out) % 240 == 0: print(len(out) // 12, "institutions", round(time.time() - t0), "s", flush=True)
O = pd.concat(out); O.to_pickle(f"{C}/thr_cesnet.pkl"); pd.DataFrame(info, columns=["inst", "coverage"]).to_csv(f"{C}/ces_info.csv", index=False)
print("done", O.shape, O.inst.nunique(), "of", len(info), round(time.time() - t0))
