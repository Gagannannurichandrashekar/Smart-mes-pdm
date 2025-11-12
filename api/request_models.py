from pydantic import BaseModel, Field
from typing import List, Optional

class Row(BaseModel):
    equipment_id: str
    timestamp: str
    runtime_hrs: float
    temp_c: float
    vibration_rms: float
    pressure_bar: float
    current_a: float
    fault_code: Optional[str] = None

class PredictRequest(BaseModel):
    rows: List[Row] = Field(default_factory=list)
