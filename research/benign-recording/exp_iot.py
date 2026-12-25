"""Part B: three IoT sites. Usage: python exp_iot.py <cache folder>. Writes thr_iot.pkl (one row per deployment and rule)."""
import sys, os, time, warnings; warnings.filterwarnings("ignore")
os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from multiprocessing import Pool
from sklearn.ensemble import HistGradientBoostingClassifier, IsolationForest
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import QuantileTransformer
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score
import thr
C = sys.argv[1]; SITES = ["iot", "iomt", "iiot"]; SEEDS = range(5)
W = {s: pd.read_pickle(f"{C}/{s}_win.pkl") for s in SITES}
FE = list(W["iot"].columns[3:42])
def ben(s):
    d = W[s]; d = d[d.label_capture.str.upper().str.startswith("BENIGN") & (d.label == "BENIGN")]
    return d.sort_values(["minute", "chain_id", "chain_age_s"], kind="stable")
def atk(s, cap, seed):
    d = W[s]; d = d[d.label != "BENIGN"]
    return pd.concat([g.sample(min(len(g), cap), random_state=seed) for _, g in d.groupby("label")])
def job(k):
    te, seed, det = k; tr = [s for s in SITES if s != te]
    b = pd.concat([ben(s).sample(20000, random_state=seed) for s in tr])[FE].fillna(0)
    if det == "IF": m = IsolationForest(n_estimators=300, random_state=seed).fit(b); f = lambda D: -m.score_samples(D[FE].fillna(0))
    else:
        a = pd.concat([atk(s, 2000, seed) for s in tr])[FE].fillna(0); X = pd.concat([a, b]); y = np.r_[np.ones(len(a)), np.zeros(len(b))]
        m = HistGradientBoostingClassifier(max_iter=150, random_state=seed) if det == "GB" else make_pipeline(QuantileTransformer(random_state=seed), LogisticRegression(max_iter=1000, class_weight="balanced"))
        m.fit(X, y); f = lambda D: m.decision_function(D[FE].fillna(0))
    tb = ben(te); ta = atk(te, 1000, seed); s, mn, sa = f(tb), tb.minute.values, f(ta)
    fam = [np.sort(sa[ta.label.values == l]) for l in np.unique(ta.label)]
    auc = roc_auc_score(np.r_[np.zeros(len(s)), np.ones(len(sa))], np.r_[s, sa]); out = []
    def add(tag, rows): d = pd.DataFrame(rows, columns=thr.COLS); d["variant"] = tag; out.append(d)
    TS = (15, 30, 60, 120, 240, 480); AS = (.01, .05)
    add("time", thr.evaluate(s, mn, fam, TS, AS))
    rng = np.random.default_rng(1000 + seed)
    for i in range(4): add(f"shuffle{i}", thr.evaluate(s[rng.permutation(len(s))], mn, fam, TS, AS))
    for h in (60, 240): add(f"H{h}", thr.evaluate(s, mn, fam, (60, 120, 240), (.05,), H=h))
    for g in (120, 240, 360): add(f"gap{g}", thr.evaluate(s, mn, fam, (60, 120), (.05,), gap=g))
    for q in (4, 6, 12, 16): add(f"m{q}", thr.evaluate(s, mn, fam, (60, 120, 240), (.05,), m=q))
    d = pd.concat(out); d["site"], d["seed"], d["det"], d["auc"] = te, seed, det, auc
    np.savez_compressed(f"{C}/thrscore_{te}_{det}_{seed}.npz", s=s.astype(np.float32), mn=mn)
    print(te, det, seed, round(auc, 3), round(time.time() - t0), "s", flush=True); return d
if __name__ == "__main__":
    t0 = time.time(); K = [(t, s, d) for s in SEEDS for t in SITES for d in ("GB", "LR", "IF")]
    with Pool(2) as p: D = pd.concat(p.imap_unordered(job, K))
    D.to_pickle(f"{C}/thr_iot.pkl"); print("done", D.shape, round(time.time() - t0))
