# Jianing Liu · Quantitative Finance
[Portfolio](https://camellia127new-hub.github.io/) · [Résumé](resume.pdf)

Six AI-assisted Python experiments share an execution engine. Start with **signal** to inspect a losing forecast after costs, then change the random seed to test whether the result persists.

## Reproduce
Run from the repository root with Python 3.12.

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run.py all > results.json
python -m unittest discover -s tests
python run.py agent --query "Atlas risk"
python run.py factors --seed 42
```

## Protocol
Seed 17 produces 1,260 sessions for 24 fictional assets with common Student-t shocks, heterogeneous noise and alternating autocorrelation. Evaluation starts at index 504. Targets use prior observations and earn the next simple return. Each session resets weights to target and charges 3 or 10 bps per dollar traded including entry and drift. No terminal liquidation. Cash earns zero. Equal weight resets daily at 3 bps. Paths sample every fifth session. Volatility uses 252 sessions per year. No borrowing costs, liquidity constraints or taxes. Synthetic experiments cannot establish investable returns.

For your own panel use `python run.py risk --csv returns.csv` with at least 525 chronological rows, 24 finite decimal returns per row, no dates or header. Use point-in-time adjusted data and check survivorship bias. The agent uses its own fictional corpus.

## Experiments

- [AI Quantitative Trading System](projects/signal/)

- [Multi-Factor Stock Selection Model](projects/factors/)

- [Portfolio Optimization](projects/allocation/)

- [Financial Risk Management](projects/risk/)

- [Reinforcement Learning for Trading](projects/policy/)

- [AI Financial Research Agent](projects/agent/)
