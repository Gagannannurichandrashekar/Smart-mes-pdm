from pydantic import BaseModel, Field
from typing import List, Optional

class Row(BaseModel):
    equipment_id: str = Field(..., example="PRESS-12", description="Equipment identifier")
    timestamp: str = Field(..., example="2025-01-15T10:00:00Z", description="ISO 8601 timestamp")
    runtime_hrs: float = Field(..., example=100.5, description="Runtime in hours")
    temp_c: float = Field(..., example=65.0, description="Temperature in Celsius")
    vibration_rms: float = Field(..., example=0.35, description="Vibration RMS value")
    pressure_bar: float = Field(..., example=125.0, description="Pressure in bar")
    current_a: float = Field(..., example=50.0, description="Current in amperes")
    fault_code: Optional[str] = Field(None, example="P0", description="Fault code (P0, P1, P2, P3)")

class PredictRequest(BaseModel):
    rows: List[Row] = Field(default_factory=list, example=[{
        "equipment_id": "PRESS-12",
        "timestamp": "2025-01-15T10:00:00Z",
        "runtime_hrs": 100.5,
        "temp_c": 65.0,
        "vibration_rms": 0.35,
        "pressure_bar": 125.0,
        "current_a": 50.0,
        "fault_code": "P0"
    }])
