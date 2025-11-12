from pathlib import Path
import joblib
import mlflow
import mlflow.lightgbm
import pandas as pd
from sklearn.model_selection import StratifiedKFold
from sklearn.metrics import roc_auc_score
import lightgbm as lgb

from .config import Config
from .schema import LABEL, ID_COL, TIMESTAMP_COL
from .data_io import read_any, write_parquet
from .cleaning import basic_clean
from .features import build_feature_matrix
from .utils import save_json

def train(input_path: str, cfg: Config = Config()) -> dict:
    mlflow.set_tracking_uri(cfg.tracking_uri)
    mlflow.set_experiment(cfg.experiment)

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

    params = dict(
        objective="binary",
        metric="auc",
        learning_rate=0.05,
        num_leaves=63,
        feature_fraction=0.8,
        bagging_fraction=0.8,
        bagging_freq=1,
        min_data_in_leaf=50,
        verbose=-1,
        seed=cfg.seed,
    )

    with mlflow.start_run(run_name="lightgbm_kfold") as run:
        mlflow.log_params(params)
        mlflow.log_param("n_features", len(features))

        models = []
        for fold, (tr, va) in enumerate(skf.split(X, y)):
            dtrain = lgb.Dataset(X.iloc[tr], label=y.iloc[tr])
            dvalid = lgb.Dataset(X.iloc[va], label=y.iloc[va])
            model = lgb.train(
                params,
                dtrain,
                valid_sets=[dvalid],
                num_boost_round=3000,
                callbacks=[lgb.early_stopping(100), lgb.log_evaluation(100)],
            )
            models.append(model)
            oof.iloc[va] = model.predict(X.iloc[va])
            mlflow.log_metric(f"auc_fold_{fold}", roc_auc_score(y.iloc[va], oof.iloc[va]))

        auc = roc_auc_score(y, oof)
        mlflow.log_metric("auc_oof", auc)

        out_dir = Path(cfg.artifact_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        joblib.dump(models, out_dir / "model.bin")
        save_json({"features": features}, out_dir / "schema.json")

        mlflow.log_artifact(str(out_dir / "model.bin"))
        mlflow.log_artifact(str(out_dir / "schema.json"))
        mlflow.set_tag("stage", "train")
        mlflow.set_tag("artifact_dir", str(out_dir))

        return {
            "run_id": run.info.run_id,
            "auc_oof": float(auc),
            "n_features": len(features),
            "features": features,
        }

if __name__ == "__main__":
    import argparse
    from .config import Config

    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    args = ap.parse_args()
    res = train(args.input, Config())
    print(res)
