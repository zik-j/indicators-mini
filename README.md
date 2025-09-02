# Indicators Mini (CLI)

A minimal Python project to compute **SMA/EMA/RSI** indicators on sample price CSV data.  
Built as a lightweight demo of data pipeline + testing + reproducible results.

## Features
- CLI tool with argparse for computing SMA, EMA, RSI
- Sample input (`data/close.csv`) and output (`data/out.csv`)
- Automated unit tests (`pytest`) to ensure correctness
- Simple and lightweight, runs in seconds

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate   # On macOS/Linux
pip install -r requirements.txt
python indicators.py --in data/close.csv --out data/out.csv --sma 3 --ema 3 --rsi 5
pytest -q
