# AI Quantitative Trading System

Can a return forecast survive trading costs? A pooled ridge model refits every 21 sessions on a trailing year of observations. Five price features feed a long–short signal with gross exposure capped at 100%. Frequent reversals make the result sensitive to fees.

Run `python run.py signal` from the [repository root](../../) after installing dependencies.

## Synthetic example

See [reference output](sample.json). Net return -11.21% vs 7.73% for equal weight. At 10 bps the model returns -48.94%.

Inspect [model.py](model.py) and [tests](../../tests/test_lab.py).
