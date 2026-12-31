import numpy as np
from engine import compare


def score(h):
    raw = np.array([h[:-5].sum(0), -h[-5:].sum(0), -h.std(0)])
    return ((raw-raw.mean(1, keepdims=True)) /
            (raw.std(1, keepdims=True)+1e-12)).mean(0)


def run(r):
    weights, ic = [], []
    for t in range(504, len(r), 21):
        s = score(r[t-63:t])
        w = np.zeros_like(s)
        w[s.argsort()[-6:]] = 1/6
        forward = r[t:t+21]
        weights.extend([w]*len(forward))
        ranks = [v.argsort().argsort() for v in [s, (1+forward).prod(0)]]
        ic.append(np.corrcoef(ranks)[0, 1])
    return dict(compare(r, weights), mean_rank_ic=np.mean(ic), monthly_ic=ic)
