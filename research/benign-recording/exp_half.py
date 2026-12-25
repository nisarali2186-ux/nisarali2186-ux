"""Reduced-target recipe on the IoT sites, with recall. Usage: python exp_half.py <cache folder>. Writes thr_half_iot.pkl."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
import exp_iot as E, thr
from multiprocessing import Pool
from sklearn.ensemble import HistGradientBoostingClassifier, IsolationForest
def job(k):
    te, seed, det = k; FE = E.FE; tr = [s for s in E.SITES if s != te]
    b = pd.concat([E.ben(s).sample(20000, random_state=seed) for s in tr])[FE].fillna(0)
    if det == "IF": m = IsolationForest(n_estimators=300, random_state=seed).fit(b); f = lambda D: -m.score_samples(D[FE].fillna(0))
    else:
        a = pd.concat([E.atk(s, 2000, seed) for s in tr])[FE].fillna(0); X = pd.concat([a, b]); y = np.r_[np.ones(len(a)), np.zeros(len(b))]
        m = HistGradientBoostingClassifier(max_iter=150, random_state=seed) if det == "GB" else E.make_pipeline(E.QuantileTransformer(random_state=seed), E.LogisticRegression(max_iter=1000, class_weight="balanced"))
        m.fit(X, y); f = lambda D: m.decision_function(D[FE].fillna(0))
    tb = E.ben(te); ta = E.atk(te, 1000, seed); s, mn, sa = f(tb), tb.minute.values, f(ta)
    fam = [np.sort(sa[ta.label.values == l]) for l in np.unique(ta.label)]; rows = []
    for T in (15, 30, 60, 120, 240, 480):
        for st in range(0, mn[-1] + 1 - T - 130 + 1, 10):
            i, j, p, q = np.searchsorted(mn, [st, st + T, st + T + 10, st + T + 130])
            if j - i < 50 or q - p < 50: continue
            c = np.sort(s[i:j])
            for bud in (.05, .01):
                for w in (1, .6, .5):
                    th = thr._iid_cert(c, bud * w, .1)
                    rows.append((te, det, seed, T, bud, w, (s[p:q] > th).mean(), np.mean([1 - np.searchsorted(g, th, "right") / len(g) for g in fam]), np.isinf(th)))
    return pd.DataFrame(rows, columns=["site", "det", "seed", "T", "budget", "target", "fpr", "recall", "inf"])
if __name__ == "__main__":
    t0 = time.time()
    with Pool(2) as p: D = pd.concat(p.imap_unordered(job, [(t, s, d) for s in range(5) for t in E.SITES for d in ("GB", "LR", "IF")]))
    D["miss"] = D.fpr > D.budget; D.to_pickle(sys.argv[1] + "/thr_half_iot.pkl"); print(round(time.time() - t0), "s")
    c = D.groupby(["site", "det", "budget", "target", "T"])[["miss", "recall", "inf"]].mean().reset_index()
    for v in ("miss", "recall", "inf"): print(v); print((c.pivot_table(index=["budget", "target"], columns="T", values=v) * 100).round(1).to_string())
    print("worst pair miss"); print((c.pivot_table(index=["budget", "target"], columns="T", values="miss", aggfunc="max") * 100).round(1).to_string())
    print((c[(c["T"] == 240) & (c.budget == .05)].pivot_table(index=["site", "det"], columns="target", values="recall") * 100).round(1).to_string())
