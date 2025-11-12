import pandas as pd
from src.features import build_feature_matrix

def test_build_feature_matrix_adds_cols():
    df = pd.DataFrame({
        "equipment_id": ["A"],
        "timestamp": ["2024-01-01T00:00:00Z"],
        "runtime_hrs": [1.0],
        "temp_c": [20.0],
        "vibration_rms": [0.1],
        "pressure_bar": [10.0],
        "current_a": [5.0],
        "fault_code": ["0"],
        "failure_within_7d": [0]
    })
    out = build_feature_matrix(df.assign(timestamp=pd.to_datetime(df.timestamp)))
    assert any(c.endswith("_mean") for c in out.columns)
