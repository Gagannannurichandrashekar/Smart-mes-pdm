from typing import List, Dict

FEATURES: List[str] = [
    "runtime_hrs",
    "temp_c",
    "vibration_rms",
    "pressure_bar",
    "current_a",
]
CATEGORICAL: List[str] = ["fault_code"]
TIMESTAMP_COL = "timestamp"
ID_COL = "equipment_id"
LABEL = "failure_within_7d"

SCHEMA: Dict[str, str] = {
    ID_COL: "string",
    TIMESTAMP_COL: "datetime",
    "runtime_hrs": "float",
    "temp_c": "float",
    "vibration_rms": "float",
    "pressure_bar": "float",
    "current_a": "float",
    "fault_code": "string",
    LABEL: "int",
}
