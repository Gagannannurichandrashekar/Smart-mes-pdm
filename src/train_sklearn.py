from pathlib import Path
import json
import joblib
import pandas as pd
from sklearn.model_selection import StratifiedKFold
from sklearn.metrics import roc_auc_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

from .config import Config
from .schema import LABEL, ID_COL, TIMESTAMP_COL
from .data_io import read_any, write_parquet
from .cleaning import basic_clean
from .features import build_feature_matrix
from .utils import save_json

def train(input_path: str, cfg: Config = Config()) -> dict:
    df = read_any(input_path)
    df = basic_clean(df)
    write_parquet(df, "data/interim/clean.parquet")
    feat_df = build_feature_matrix(df)

    non_feats = [ID_COL, TIMESTAMP_COL, LABEL]
    features = [c for c in feat_df.columns if c not in non_feats]

    X = feat_df[features]
    y = feat_df[LABEL].astype(int)

    skf = StratifiedKFold(n_splits=cfg.n_folds, shuffle=True, random_state=cfg.seed)
    oof = pd.Series(0.0, index=y.index)

    models = []
    for tr, va in skf.split(X, y):
        pipe = Pipeline([
            ("scaler", StandardScaler(with_mean=False)),
            ("lr", LogisticRegression(max_iter=1000))
        ])
        pipe.fit(X.iloc[tr], y.iloc[tr])
        models.append(pipe)
        if hasattr(pipe, "predict_proba"):
            oof.iloc[va] = pipe.predict_proba(X.iloc[va])[:,1]
        else:
            # fallback to decision function scaled
            scores = pipe.decision_function(X.iloc[va])
            import numpy as np
            oof.iloc[va] = 1/(1+np.exp(-scores))

    auc = roc_auc_score(y, oof)

    out_dir = Path(cfg.artifact_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    joblib.dump(models, out_dir / "model.bin")
    save_json({"features": features}, out_dir / "schema.json")

    return {"auc_oof": float(auc), "n_features": len(features), "features": features}

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    args = ap.parse_args()
    res = train(args.input)
    print(res)
