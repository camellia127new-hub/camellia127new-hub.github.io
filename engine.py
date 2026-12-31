"""Daily simple returns. A target at t sees observations strictly before t."""
import numpy as np


def market(seed=17):
    rng = np.random.default_rng(seed)
    common = rng.standard_t(6, (1260, 1)) * .006
    noise = rng.normal(size=(1260, 24)) * np.linspace(.007, .022, 24)
    r = .0003 + common + noise
    for t in range(1, len(r)):
        r[t] += (.09 if t // 210 % 2 else -.06) * r[t-1]
    return r


def evaluate(r, targets, fee=3):
    previous = np.zeros(r.shape[1])
    rows = []
    for ret, target in zip(r, targets, strict=True):
        turnover = abs(target - previous).sum()
        gross = target @ ret
        net = gross - turnover * fee / 10000
        rows.append((net, turnover))
        previous = target * (1 + ret) / (1 + net)
    net, trades = np.array(rows).T
    wealth = np.r_[1, (1 + net).cumprod()]
    return dict(total_return=wealth[-1]-1, annual_vol=net.std()*np.sqrt(252),
                drawdown=min(wealth/np.maximum.accumulate(wealth)-1),
                turnover=trades.sum(), path=wealth[::5].round(5).tolist())


def compare(r, w):
    test = r[-len(w):]
    return dict(model=evaluate(test, w), expensive=evaluate(test, w, 10),
                equal=evaluate(test, np.ones_like(test)/test.shape[1]))
