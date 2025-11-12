from dataclasses import dataclass
import os

@dataclass
class Config:
    tracking_uri: str = os.getenv("TRACKING_URI", "file:./models/mlruns")
    experiment: str = os.getenv("MLFLOW_EXPERIMENT", "smart-mes-pdm")
    artifact_dir: str = os.getenv("ARTIFACT_DIR", "./models/latest")
    model_name: str = os.getenv("MODEL_NAME", "lightgbm_pdm")
    seed: int = int(os.getenv("SEED", 42))
    n_folds: int = int(os.getenv("N_FOLDS", 5))
