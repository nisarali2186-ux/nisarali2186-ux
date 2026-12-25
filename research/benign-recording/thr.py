"""Threshold rules for a false-alarm budget, and the evaluation protocol. numpy/scipy only."""
import numpy as np
from scipy.stats import binom, t as tdist, norm

def _iid_cert(x, a, dl):
    n = len(x); k = int(binom.ppf(1 - dl, n, 1 - a)) + 1
    return x[k - 1] if k <= n else np.inf

def thresholds(c, mc, T, a, dl, H, nH, m=8):
    """c: calibration scores, mc: minute of each score (0..T-1), H: evaluation length (min), nH: scores per evaluation period.
    Returns one threshold per rule. Every rule sees calibration scores only."""
    o = np.argsort(c, kind="stable"); x = c[o]; n = len(x); out = {}
    out["plain"] = x[min(n - 1, int(np.ceil((n + 1) * (1 - a))) - 1)]              # split-conformal quantile
    out["certified"] = _iid_cert(x, a, dl)                                        # order statistic, independent scores
    i = np.arange(n); r = (n - 1 - i) / n                                          # share above x[i]
    ok = r + norm.ppf(1 - dl) * np.sqrt(np.maximum(r, 1 / n) * (1 - r) * (1 / n + 1 / nH)) <= a
    out["iid-pred"] = x[np.argmax(ok)] if ok.any() else np.inf                     # as block, but assumes independence
    _, f = np.unique(mc, return_index=True)
    out["thinned"] = _iid_cert(np.sort(c[f]), a, dl)                              # first score of each minute only
    b = np.minimum(mc * m // T, m - 1).astype(int); nb = np.bincount(b, minlength=m)
    if (nb == 0).any(): out["block"] = np.inf
    else:
        oh = np.zeros((n, m), np.float32); oh[i, b[o]] = 1
        R = (nb - np.cumsum(oh, 0)) / nb                                          # share above x[i], per block
        ub = R.mean(1) + tdist.ppf(1 - dl, m - 1) * np.sqrt(1 / m + T / m / H) * R.std(1, ddof=1)
        bad = np.flatnonzero(ub > a); j = bad[-1] + 1 if len(bad) else 0
        out["block"] = x[j] if j < n else np.inf                                   # upper prediction bound from 8 blocks
    return out

def evaluate(s, mn, fam, Ts, As, dl=.1, H=120, gap=10, step=10, m=8):
    """s: scores in time order, mn: minute index, fam: list of sorted attack-score arrays (one per family)."""
    rows = []; last = mn[-1] + 1
    for T in Ts:
        for st in range(0, last - T - gap - H + 1, step):
            i, j, k, l = np.searchsorted(mn, [st, st + T, st + T + gap, st + T + gap + H])
            if j - i < 50 or l - k < 50: continue
            te = s[k:l]
            for a in As:
                for r, th in thresholds(s[i:j], mn[i:j] - st, T, a, dl, H, l - k, m).items():
                    rec = np.mean([1 - np.searchsorted(f, th, "right") / len(f) for f in fam]) if fam else np.nan
                    rows.append((T, st, a, r, float((te > th).mean()), rec, np.isinf(th)))
    return rows
COLS = ["T", "start", "alpha", "rule", "fpr", "recall", "infeasible"]
