import argparse
import pandas as pd
import numpy as np

def sma(series: pd.Series, window: int) -> pd.Series:
    return series.rolling(window=window, min_periods=window).mean()

def ema(series: pd.Series, span: int) -> pd.Series:
    return series.ewm(span=span, adjust=False).mean()

def rsi(series: pd.Series, window: int = 14) -> pd.Series:
    delta = series.diff()
    gain = (delta.clip(lower=0)).rolling(window).mean()
    loss = (-delta.clip(upper=0)).rolling(window).mean()
    rs = gain / (loss.replace(0, np.nan))
    out = 100 - (100 / (1 + rs))
    return out

def compute(df: pd.DataFrame, win_sma=3, win_ema=3, win_rsi=5) -> pd.DataFrame:
    out = df.copy()
    out[f"sma{win_sma}"] = sma(out["close"], win_sma)
    out[f"ema{win_ema}"] = ema(out["close"], win_ema)
    out[f"rsi{win_rsi}"] = rsi(out["close"], win_rsi)
    return out

def main():
    ap = argparse.ArgumentParser(description="Compute SMA/EMA/RSI for a price CSV.")
    ap.add_argument("--in", dest="inp", default="data/close.csv", help="input CSV with columns: date,close")
    ap.add_argument("--out", dest="out", default="data/out.csv", help="output CSV path")
    ap.add_argument("--sma", type=int, default=3)
    ap.add_argument("--ema", type=int, default=3)
    ap.add_argument("--rsi", type=int, default=5)
    args = ap.parse_args()

    df = pd.read_csv(args.inp, parse_dates=["date"])
    res = compute(df, args.sma, args.ema, args.rsi)
    res.to_csv(args.out, index=False)
    print(f"Saved indicators to {args.out}")
    print(res.tail(3))

if __name__ == "__main__":
    main()
