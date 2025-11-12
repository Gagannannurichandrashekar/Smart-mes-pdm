from __future__ import annotations
from pathlib import Path
from typing import Union
import json
import joblib
import numpy as np
import pandas as pd
from .schema import ID_COL, TIMESTAMP_COL
from .cleaning import basic_clean
from .features import build_feature_matrix

class Predictor:
    def __init__(self, model_dir: Union[str, Path] = "./models/latest"):
        p = Path(model_dir)
        self.models = joblib.load(p / "model.bin")
        self.features = json.loads((p / "schema.json").read_text())["features"]

    def _predict_with_model(self, model, X):
        # LightGBM Booster
        if hasattr(model, "predict") and not hasattr(model, "predict_proba"):
            try:
                return model.predict(X)
            except TypeError:
                pass
        # scikit-learn pipeline/estimator
        if hasattr(model, "predict_proba"):
            return model.predict_proba(X)[:, 1]
        if hasattr(model, "decision_function"):
            scores = model.decision_function(X)
            return 1/(1+np.exp(-scores))
        # last resort
        return model.predict(X)

    def predict_df(self, df: pd.DataFrame) -> pd.DataFrame:
        df = basic_clean(df)
        feat_df = build_feature_matrix(df)
        X = feat_df[self.features]
        preds = np.mean([self._predict_with_model(m, X) for m in self.models], axis=0)
        out = df[[ID_COL, TIMESTAMP_COL]].copy()
        out["failure_score"] = preds
        return out
