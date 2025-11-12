import pandas as pd
from src.train_sklearn import train

def test_train_sklearn_smoke(tmp_path):
    df = pd.DataFrame({
        "equipment_id": ["A"]*50 + ["B"]*50,
        "timestamp": pd.date_range("2024-01-01", periods=100, freq="H", tz="UTC"),
        "runtime_hrs": range(100),
        "temp_c": 20,
        "vibration_rms": 0.1,
        "pressure_bar": 10,
        "current_a": 5,
        "fault_code": "0",
        "failure_within_7d": [0]*50 + [1]*50,
    })
    p = tmp_path / "toy.csv"
    df.to_csv(p, index=False)
    res = train(str(p))
    assert res["auc_oof"] >= 0.5
