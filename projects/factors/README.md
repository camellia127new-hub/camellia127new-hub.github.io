# Multi-Factor Stock Selection Model

Do recent winners keep leading? Every 21 sessions, the model ranks 24 stocks by standardized momentum, short-term reversal and low volatility. It holds six names and checks rank correlation against the next period. The small universe makes rankings noisy.

Run `python run.py factors` from the [repository root](../../) after installing dependencies.

## Synthetic example

See [reference output](sample.json). Net return 33.74% vs 7.73% for equal weight. At 10 bps the model returns 28.94%.

Inspect [model.py](model.py) and [tests](../../tests/test_lab.py).
