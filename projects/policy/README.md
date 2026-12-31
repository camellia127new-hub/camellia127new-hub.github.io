# Reinforcement Learning for Trading

When should a policy hold cash? Tabular Q-learning uses trend, volatility and current exposure to switch between cash and a synthetic index. The policy trains for 60 passes on 504 sessions and freezes before evaluation. Repeated training on one path can overfit.

Run `python run.py policy` from the [repository root](../../) after installing dependencies.

## Synthetic example

See [reference output](sample.json). Net return 16.91% vs 8.01% for equal weight. At 10 bps the model returns -0.90%.

Inspect [model.py](model.py) and [tests](../../tests/test_lab.py).
