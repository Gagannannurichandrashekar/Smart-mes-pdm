import pandas as pd
import numpy as np
from .schema import TIMESTAMP_COL, ID_COL

def basic_clean(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df[TIMESTAMP_COL] = pd.to_datetime(df[TIMESTAMP_COL], errors="coerce", utc=True)
    df = df.dropna(subset=[TIMESTAMP_COL, ID_COL])
    df = df.sort_values([ID_COL, TIMESTAMP_COL])

    clip_ranges = {
        "temp_c": (-40, 200),
        "pressure_bar": (0, 400),
        "current_a": (0, 300),
        "vibration_rms": (0, 100),
        "runtime_hrs": (0, np.inf),
    }
    for k, (lo, hi) in clip_ranges.items():
        if k in df:
            df[k] = df[k].clip(lower=lo, upper=hi)

    df = df.groupby(ID_COL).apply(lambda g: g.ffill().bfill()).reset_index(drop=True)
    return df
