import numpy as np
from engine import compare


def features(history):
    momentum = history[-20:].sum(0)
    return np.column_stack([history[-1], history[-5:].sum(0), momentum,
                            history[-20:].std(0), momentum * history[-1]])


def targets(r):
    x = np.array([features(r[t-20:t]) for t in range(20, len(r))])
    for t in range(504, len(r)):
        if (t-504) % 21 == 0:
            train = x[t-272:t-20].reshape(-1, 5)
            y = r[t-252:t].ravel()
            center, scale = train.mean(0), train.std(0)+1e-10
            z = (train-center)/scale
            beta = np.linalg.solve(z.T@z + 500*np.eye(5), z.T@y)
        prediction = ((x[t-20]-center)/scale) @ beta
        size = np.tanh(prediction/.002)
        yield size / max(1, abs(size).sum())


def run(r):
    return compare(r, list(targets(r)))
