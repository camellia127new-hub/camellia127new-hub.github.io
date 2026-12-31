import numpy as np


def tail(loss, level=.975):
    var = np.quantile(loss, level)
    return var, loss[loss >= var].mean()


def run(r):
    loss = -r.mean(1)
    limits = np.array([tail(loss[t-252:t]) for t in range(504, len(r))])
    breached = loss[504:] > limits[:, 0]
    rng = np.random.default_rng(21)
    samples = rng.choice(loss[-252:], (500, 252))
    bounds = np.quantile(np.quantile(samples, .975, axis=1), [.025, .975])
    vol = r[-252:].std(0)
    return dict(zip(['VaR', 'CVaR'], tail(loss[-252:])),
                bootstrap_interval=bounds.tolist(), breach_rate=breached.mean(),
                breaches=int(breached.sum()), uniform_crash=.08,
                volatility_shock=3*vol.mean(), risk_path=limits[::5].tolist())
