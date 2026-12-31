import numpy as np
from engine import compare


def state(x, t, position):
    trend = np.digitize(x[t-5:t].sum(), [-.01, .01])
    return trend, int(x[t-20:t].std() > .008), position


def train(x):
    rng = np.random.default_rng(12)
    q = np.zeros((3, 2, 2, 2))
    for episode in range(60):
        pos = 0
        for t in range(20, len(x)):
            s = state(x, t, pos)
            a = rng.integers(2) if rng.random() < .25 else q[s].argmax()
            reward = a*x[t] - .0003*abs(a-pos)
            future = 0 if t == len(x)-1 else q[state(x, t+1, a)].max()
            q[s][a] += .08*(reward + .9*future - q[s][a])
            pos = a
    return q


def run(r):
    x = r.mean(1)
    q = train(x[:504])
    pos, w = 0, []
    for t in range(504, len(r)):
        pos = q[state(x, t, pos)].argmax()
        w.append([pos])
    return dict(compare(x[:, None], np.array(w)), invested=np.mean(w),
                action_values=q.tolist())
