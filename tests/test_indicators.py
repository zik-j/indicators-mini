import os, sys
# 把项目根目录加入模块搜索路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from indicators import compute
import pandas as pd

def test_compute_shapes():
    df = pd.DataFrame({"close":[100,101,102,103,104,105]})
    out = compute(df, 3, 3, 3)
    assert {"sma3","ema3","rsi3"} <= set(out.columns)
    assert len(out) == len(df)
