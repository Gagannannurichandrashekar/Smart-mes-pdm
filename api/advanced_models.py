from pydantic import BaseModel
from typing import List, Optional, Dict
from datetime import datetime

class HealthScoreResponse(BaseModel):
    equipment_id: str
    health_score: float  # 0-100
    risk_level: str
    trend: str  # improving, stable, deteriorating
    last_prediction: Optional[datetime] = None
    prediction_count: int
    recommendations: List[str]

class TimeSeriesPoint(BaseModel):
    timestamp: str
    failure_score: float
    risk_level: str

class TimeSeriesResponse(BaseModel):
    equipment_id: str
    data_points: List[TimeSeriesPoint]
    trend: str
    average_score: float
    min_score: float
    max_score: float

class FilterRequest(BaseModel):
    equipment_ids: Optional[List[str]] = None
    risk_levels: Optional[List[str]] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    min_score: Optional[float] = None
    max_score: Optional[float] = None

class PerformanceMetrics(BaseModel):
    total_requests: int
    average_response_time_ms: float
    predictions_count: int
    average_prediction_time_ms: float
    uptime_seconds: float
    error_rate: float

class AlertConfig(BaseModel):
    enabled: bool
    critical_threshold: float = 0.7
    high_threshold: float = 0.5
    email_recipients: List[str] = []
    webhook_url: Optional[str] = None

class AlertResponse(BaseModel):
    equipment_id: str
    risk_level: str
    failure_score: float
    timestamp: str
    message: str
    alert_type: str  # critical, high

