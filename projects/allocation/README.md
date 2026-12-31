# Portfolio Optimization

How much risk can diversification remove? Projected gradient descent minimizes trailing variance with 25% diagonal covariance shrinkage. Monthly targets cap each holding at 12%. Lower estimated variance can still come at the expense of realized return.

Run `python run.py allocation` from the [repository root](../../) after installing dependencies.

## Synthetic example

See [reference output](sample.json). Net return 3.83% vs 7.73% for equal weight. At 10 bps the model returns 2.86%.

Inspect [model.py](model.py) and [tests](../../tests/test_lab.py).
