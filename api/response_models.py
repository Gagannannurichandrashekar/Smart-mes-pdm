from pydantic import BaseModel
from typing import List, Optional
from enum import Enum

class RiskLevel(str, Enum):
    LOW = "LOW"
    MODERATE = "MODERATE"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"

class PredictItem(BaseModel):
    equipment_id: str
    timestamp: str
    failure_score: float
    risk_level: RiskLevel
    recommendation: str
    maintenance_priority: int  # 1-4, where 4 is most urgent

class PredictResponse(BaseModel):
    predictions: List[PredictItem]
    summary: Optional[dict] = None

class ModelInfo(BaseModel):
    version: str
    model_type: str
    training_date: Optional[str] = None
    performance_metrics: dict
    feature_count: int
    features: List[str]
    
    class Config:
        protected_namespaces = ()

class AnalyticsResponse(BaseModel):
    total_predictions: int
    risk_distribution: dict
    average_failure_score: float
    high_risk_count: int
    equipment_count: int
    predictions_by_equipment: dict
