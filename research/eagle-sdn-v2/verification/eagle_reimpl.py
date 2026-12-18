"""Independent clean-room re-implementation of the EAGLE-SDN conditional routing
model, written only from the description in the anonymous v2 manuscript
(main.tex, sections 'Conditional routing and suppression', 'Admission, delivery
and delay proxy', 'Graphs and traffic', 'Statistics').  It does NOT use the
original code.  RNG streams differ from the original, so per-seed values will
not match; means should agree within the reported 95% intervals if the
description is complete and the archived numbers were produced by that model.
"""
import itertools, json, sys
import numpy as np
import networkx as nx

N_WIN, ATT_ON, ATT_OFF, SUP_ON, SUP_OFF = 60, 20, 50, 22, 52
BENIGN_TOTAL = 125.0
ATTACK_RATES = [0, 60, 120, 180, 240]
BETA = 3.2
SCHEMES = ["EAGLE-S", "EAGLE-noS", "Equal3-S", "SP", "SP-S"]


def build_graph(n):
    g = nx.Graph()
    for i in range(n):
        for j in ((i + 1) % n, (i + 3) % n):
            a, b = min(i, j), max(i, j)
            g.add_edge(a, b)
    for a, b in g.edges():
        a, b = min(a, b), max(a, b)
        g[a][b]["cap"] = 80 + 10 * ((7 * a + 3 * b) % 8)
        g[a][b]["delay"] = 2 + ((3 * a + 5 * b) % 4)
    return g


def ekey(a, b):
    return (a, b) if a < b else (b, a)


def path_edges(p):
    return [ekey(p[i], p[i + 1]) for i in range(len(p) - 1)]


def setup(n):
    g = build_graph(n)
    edges = sorted(ekey(a, b) for a, b in g.edges())
    eidx = {e: k for k, e in enumerate(edges)}
    cap = np.array([g[a][b]["cap"] for a, b in edges], float)
    dly = np.array([g[a][b]["delay"] for a, b in edges], float)
    sources = [0, 1, 2, 3, 5]
    services = list(range(n - 4, n))
    flows = [(sources[f % 5], services[(f // 5) % 4]) for f in range(44)]
    cands = {}
    for s, d in set(flows):
        gen = nx.shortest_simple_paths(g, s, d, weight="delay")
        cands[(s, d)] = [[eidx[e] for e in path_edges(p)] for p in itertools.islice(gen, 5)]
    att_paths = {s: [eidx[e] for e in path_edges(nx.dijkstra_path(g, s, n - 1, weight="delay"))]
                 for s in sources}
    return dict(g=g, cap=cap, dly=dly, flows=flows, cands=cands, sources=sources,
                att_paths=att_paths, m=len(edges))


def run(T, scheme, rate, seed, residual=0.2):
    rng = np.random.default_rng(seed)  # same seed => paired demand across schemes
    shares = rng.dirichlet(np.ones(5))
    W = rng.lognormal(0.0, 0.35, size=(N_WIN, 44))
    W = W / W.sum(1, keepdims=True) * BENIGN_TOTAL
    cap, dly, m = T["cap"], T["dly"], T["m"]
    suppress = scheme.endswith("-S")
    u_prev = np.zeros(m); r_prev = np.zeros(m)
    out = []
    for t in range(N_WIN):
        att_on = ATT_ON <= t < ATT_OFF
        a_load = np.zeros(m)
        if att_on and rate > 0:
            frac = residual if (suppress and SUP_ON <= t < SUP_OFF) else 1.0
            for s, sh in zip(T["sources"], shares):
                a_load[T["att_paths"][s]] += rate * sh * frac
        # path selection
        cost = 0.25 * dly / dly.max() + 0.45 * u_prev ** 2 + 0.20 * r_prev + 0.10 * (1.0 if att_on else 0.0) * u_prev
        assign = []  # (path_edge_idx, rate)
        for f, (s, d) in enumerate(T["flows"]):
            cs = T["cands"][(s, d)]
            x = W[t, f]
            if scheme in ("SP", "SP-S"):
                assign.append((cs[0], x))
            elif scheme == "Equal3-S":
                for p in cs[:3]:
                    assign.append((p, x / 3))
            else:
                pc = np.array([cost[p].sum() for p in cs])
                sel = np.argsort(pc, kind="stable")[:3]
                c = pc[sel]
                w = np.exp(-BETA * (c - c.min())); w /= w.sum()
                for k, wk in zip(sel, w):
                    assign.append((cs[k], x * wk))
        b_load = np.zeros(m)
        for p, x in assign:
            b_load[p] += x
        y = b_load + a_load
        u = y / cap
        with np.errstate(divide="ignore"):
            adm = np.where(y > 0, np.minimum(1.0, cap / np.where(y > 0, y, 1)), 1.0)
        q = 100 * u / (1 + u)
        lat = dly + 1000 * (12000 * q) / (1e6 * cap)
        deliv = 0.0; dsum = 0.0
        for p, x in assign:
            f = adm[p].min(); xd = x * f
            deliv += xd; dsum += xd * lat[p].sum()
        out.append((deliv / BENIGN_TOTAL * 100, deliv, dsum / deliv if deliv > 0 else np.nan, u.max()))
        u_prev = u
        r_prev = np.where(y > 0, a_load / np.where(y > 0, y, 1), 0.0)
    o = np.array(out[ATT_ON:ATT_OFF])
    return o.mean(0)


def main():
    from scipy import stats
    res = {}
    for n in (12, 24):
        T = setup(n)
        for rate in ATTACK_RATES:
            for sc in SCHEMES:
                arr = np.array([run(T, sc, rate, 1000 * n + 10 * rate + s) for s in range(20)])
                mu = arr.mean(0); hw = stats.t.ppf(0.975, 19) * arr.std(0, ddof=1) / np.sqrt(20)
                res[f"{n}|{int(rate/240*100)}|{sc}"] = dict(mean=mu.round(4).tolist(), hw=hw.round(4).tolist())
    json.dump(res, open(sys.argv[1], "w"), indent=1)


if __name__ == "__main__":
    main()
