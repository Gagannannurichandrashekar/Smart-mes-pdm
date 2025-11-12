from pathlib import Path
from typing import Union
import pandas as pd

try:
    import polars as pl
    HAS_POLARS = True
except ImportError:
    HAS_POLARS = False

RAW = Path("data/raw")
PROCESSED = Path("data/processed")
INTERIM = Path("data/interim")

for p in (RAW, PROCESSED, INTERIM):
    p.mkdir(parents=True, exist_ok=True)

def read_any(path: Union[str, Path]) -> pd.DataFrame:
    p = Path(path)
    if p.suffix.lower() in {".parquet", ".pq"}:
        if HAS_POLARS:
            try:
                return pl.read_parquet(p).to_pandas()
            except Exception:
                pass
        try:
            return pd.read_parquet(p)
        except Exception:
            # Fallback to CSV if parquet fails
            return pd.read_csv(p)
    return pd.read_csv(p)

def write_parquet(df: pd.DataFrame, path: Union[str, Path]) -> None:
    p = Path(path)
    if HAS_POLARS:
        try:
            pl.from_pandas(df).write_parquet(str(p))
            return
        except Exception:
            pass
    try:
        df.to_parquet(str(p))
        return
    except Exception:
        # Fallback to CSV if parquet writing fails
        df.to_csv(str(p.with_suffix(".csv")), index=False)
