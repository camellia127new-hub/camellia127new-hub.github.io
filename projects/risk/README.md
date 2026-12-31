# Financial Risk Management

How often do losses exceed the forecast? A rolling 252-day window estimates one-day 97.5% historical VaR and average tail loss. A bootstrap measures threshold uncertainty. Two scenarios apply an 8% crash and simultaneous three-sigma losses. The bootstrap ignores serial dependence.

Run `python run.py risk` from the [repository root](../../) after installing dependencies.

## Synthetic example

See [reference output](sample.json).

Inspect [model.py](model.py) and [tests](../../tests/test_lab.py).
