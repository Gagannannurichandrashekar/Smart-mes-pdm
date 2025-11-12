import pandas as pd
import numpy as np
from .schema import ID_COL, TIMESTAMP_COL, FEATURES, CATEGORICAL

def add_time_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["hour"] = df[TIMESTAMP_COL].dt.hour
    df["dow"] = df[TIMESTAMP_COL].dt.dayofweek
    return df

def rolling_stats(df: pd.DataFrame, windows=(3, 6, 12)) -> pd.DataFrame:
    df = df.copy()
    df = df.sort_values([ID_COL, TIMESTAMP_COL])
    for w in windows:
        for col in FEATURES:
            if col in df.columns:
                r = df.groupby(ID_COL)[col].rolling(w, min_periods=1)
                df[f"{col}_roll{w}_mean"] = r.mean().reset_index(level=0, drop=True)
                df[f"{col}_roll{w}_std"] = r.std().reset_index(level=0, drop=True)
    return df

def encode_categoricals(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    for col in CATEGORICAL:
        if col in df:
            df[col] = df[col].astype("category").cat.codes
    return df

def build_feature_matrix(df: pd.DataFrame) -> pd.DataFrame:
    df = add_time_features(df)
    df = rolling_stats(df)
    df = encode_categoricals(df)
    # Final cleanup: replace any remaining NaN/inf
    df = df.fillna(0)
    df = df.replace([np.inf, -np.inf], 0)
    return df
