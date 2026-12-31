import numpy as np
from engine import compare


def optimize(h, cap=.12):
    cov = np.cov(h.T)
    cov = .75*cov + .25*np.diag(cov.diagonal())
    step = 1/max(np.linalg.eigvalsh(cov)[-1], 1e-12)
    w = np.ones(len(cov))/len(cov)
    if cap*len(w) < 1:
        raise ValueError('Infeasible weight cap')
    for _ in range(400):
        v = w - step*cov@w
        lo, hi = v.min()-cap, v.max()
        for _ in range(42):
            mid = (lo+hi)/2
            if np.clip(v-mid, 0, cap).sum() > 1:
                lo = mid
            else:
                hi = mid
        new = np.clip(v-mid, 0, cap)
        if abs(new-w).max() < 1e-8:
            return new
        w = new
    return w


def run(r):
    w = [optimize(r[t-252:t]) for t in range(504, len(r), 21)]
    return dict(compare(r, np.repeat(w, 21, axis=0)[:len(r)-504]),
                last_weights=w[-1].tolist())
