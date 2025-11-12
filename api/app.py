from fastapi import FastAPI, HTTPException, BackgroundTasks, Query, Request
from fastapi.responses import FileResponse, JSONResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from .request_models import PredictRequest
from .response_models import PredictResponse, PredictItem, ModelInfo, AnalyticsResponse, RiskLevel
from .advanced_models import (
    HealthScoreResponse, TimeSeriesResponse, TimeSeriesPoint, FilterRequest, 
    PerformanceMetrics, AlertConfig, AlertResponse
)
from .middleware import RequestLoggingMiddleware, RateLimitMiddleware, SecurityHeadersMiddleware
from src.infer import Predictor
from src.utils import get_risk_level, load_json, save_json
import pandas as pd
import numpy as np
from pathlib import Path
import logging
import json
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import os
import time

# logging setup - keeping it simple for now
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('api.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

# TODO: maybe add more config options later
app = FastAPI(
    title="Smart MES PDM API",
    version="0.1.0",
    description="Predictive Maintenance API for Automotive Industry",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS - allowing all for now, should restrict in prod
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # TODO: change this for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# middleware setup
app.add_middleware(RequestLoggingMiddleware)
app.add_middleware(SecurityHeadersMiddleware)
# rate limiting disabled for now - uncomment if needed
# app.add_middleware(RateLimitMiddleware, requests_per_minute=100)

# storing predictions in json file for now
# might move to db later if we get more data
HISTORY_FILE = Path("data/processed/prediction_history.json")
HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)

# lazy loading the model - don't want it to crash on startup if model is missing
_predictor = None

def get_predictor():
    global _predictor
    if _predictor is None:
        model_dir = Path("./models/latest")
        # check if model files exist
        if not (model_dir / "model.bin").exists() or not (model_dir / "schema.json").exists():
            raise ValueError("Model not found. Please train the model first using 'make train' or 'make train-sklearn'")
        try:
            _predictor = Predictor(str(model_dir))
        except Exception as e:
            logger.error(f"Failed to load predictor: {e}")
            # model might be corrupted or incompatible
            raise ValueError(f"Failed to load model: {str(e)}. Model may be corrupted. Please retrain.")
    return _predictor

@app.get("/")
def root():
    """just returns basic api info"""
    return {
        "name": "Smart MES PDM API",
        "version": "0.1.0",
        "description": "Predictive Maintenance API for Automotive Industry",
        "endpoints": {
            "health": "/health",
            "predict": "/predict",
            "model_info": "/model/info",
            "analytics": "/analytics",
            "equipment_history": "/equipment/{equipment_id}/history",
            "export": "/export/predictions",
            "dashboard": "/dashboard",
            "docs": "/docs",
            "redoc": "/redoc",
            "advanced": {
                "health_score": "/advanced/health-score/{equipment_id}",
                "time_series": "/advanced/time-series/{equipment_id}",
                "filter_predictions": "/advanced/filter-predictions",
                "performance": "/advanced/performance",
                "equipment_ranking": "/advanced/equipment/ranking",
                "search": "/advanced/search"
            }
        },
        "status": "running",
        "documentation": "/docs"
    }

@app.get("/health")
def health():
    """health check - returns system status and model info"""
    from .monitoring import get_system_health, check_dependencies
    
    # check if model is loaded
    try:
        predictor = get_predictor()
        model_loaded = True
        model_status = "ready"
    except Exception as e:
        model_loaded = False
        model_status = f"error: {str(e)[:50]}"
    
    # get system metrics
    system_health = get_system_health()
    dependencies = check_dependencies()
    
    # determine overall status
    overall_status = "healthy"
    if not model_loaded:
        overall_status = "degraded"
    if system_health.get("status") != "healthy":
        overall_status = "warning"
    
    return {
        "status": overall_status,
        "timestamp": datetime.now().isoformat(),
        "model": {
            "loaded": model_loaded,
            "status": model_status
        },
        "system": system_health.get("system", {}),
        "dependencies": dependencies.get("dependencies", {}),
        "api_version": "0.1.0"
    }

@app.get("/model/info", response_model=ModelInfo)
def model_info():
    """returns model metadata and performance stuff"""
    try:
        predictor = get_predictor()
        model_dir = Path("./models/latest")
        schema_file = model_dir / "schema.json"
        
        if schema_file.exists():
            schema = load_json(schema_file)
            features = schema.get("features", [])
        else:
            features = []
        
        # try to get training metadata if it exists
        training_info = {}
        info_file = model_dir / "training_info.json"
        if info_file.exists():
            training_info = load_json(info_file)
        
        return ModelInfo(
            version="0.1.0",
            model_type="Ensemble (LightGBM/Scikit-learn)",
            training_date=training_info.get("training_date"),
            performance_metrics={
                "auc_score": training_info.get("auc_oof", "N/A"),
                "n_features": len(features),
                "n_folds": training_info.get("n_folds", "N/A")
            },
            feature_count=len(features),
            features=features[:20]  # only showing first 20 to keep response size reasonable
        )
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Model info unavailable: {str(e)}")

@app.get("/analytics", response_model=AnalyticsResponse)
def analytics():
    """returns analytics from stored predictions"""
    history = load_json(HISTORY_FILE)
    predictions = history.get("predictions", [])
    
    # handle empty case
    if not predictions:
        return AnalyticsResponse(
            total_predictions=0,
            risk_distribution={"LOW": 0, "MODERATE": 0, "HIGH": 0, "CRITICAL": 0},
            average_failure_score=0.0,
            high_risk_count=0,
            equipment_count=0,
            predictions_by_equipment={}
        )
    
    df = pd.DataFrame(predictions)
    
    # calculate risk distribution
    risk_dist = df["risk_level"].value_counts().to_dict()
    risk_distribution = {
        "LOW": int(risk_dist.get("LOW", 0)),
        "MODERATE": int(risk_dist.get("MODERATE", 0)),
        "HIGH": int(risk_dist.get("HIGH", 0)),
        "CRITICAL": int(risk_dist.get("CRITICAL", 0))
    }
    
    avg_score = float(df["failure_score"].mean()) if "failure_score" in df.columns else 0.0
    high_risk = risk_distribution["HIGH"] + risk_distribution["CRITICAL"]
    equipment_count = df["equipment_id"].nunique() if "equipment_id" in df.columns else 0
    
    # top equipment by prediction count
    if "equipment_id" in df.columns:
        predictions_by_equipment = df["equipment_id"].value_counts().head(10).to_dict()
    else:
        predictions_by_equipment = {}
    
    return AnalyticsResponse(
        total_predictions=len(predictions),
        risk_distribution=risk_distribution,
        average_failure_score=avg_score,
        high_risk_count=high_risk,
        equipment_count=equipment_count,
        predictions_by_equipment={str(k): int(v) for k, v in predictions_by_equipment.items()}
    )

@app.get("/equipment/{equipment_id}/history")
def equipment_history(equipment_id: str, limit: int = 100):
    """get prediction history for a specific equipment"""
    history = load_json(HISTORY_FILE)
    predictions = history.get("predictions", [])
    
    # filter by equipment
    equipment_predictions = [
        p for p in predictions 
        if p.get("equipment_id") == equipment_id
    ]
    
    # sort newest first and limit results
    equipment_predictions.sort(key=lambda x: x.get("prediction_time", ""), reverse=True)
    equipment_predictions = equipment_predictions[:limit]
    
    if not equipment_predictions:
        return {
            "equipment_id": equipment_id,
            "total_predictions": 0,
            "history": [],
            "message": "No history found for this equipment"
        }
    
    # simple trend calculation
    scores = [p.get("failure_score", 0) for p in equipment_predictions]
    
    return {
        "equipment_id": equipment_id,
        "total_predictions": len(equipment_predictions),
        "average_failure_score": float(np.mean(scores)) if scores else 0.0,
        "current_risk_level": equipment_predictions[0].get("risk_level", "UNKNOWN"),
        "trend": "increasing" if len(scores) > 1 and scores[0] > scores[-1] else "stable",
        "history": equipment_predictions
    }

@app.post("/predict/batch")
def predict_batch(file: bytes = None):
    """Batch prediction from CSV file"""
    # This is a placeholder - would need file upload handling
    return {"message": "Batch prediction endpoint - upload CSV file with equipment data"}

@app.get("/dashboard", response_class=HTMLResponse)
def dashboard():
    """Serve the dashboard HTML page"""
    dashboard_path = Path(__file__).parent / "static" / "dashboard.html"
    if dashboard_path.exists():
        return dashboard_path.read_text()
    return "<h1>Dashboard not found</h1>"

@app.get("/export/predictions")
def export_predictions(format: str = "json"):
    """Export prediction history"""
    history = load_json(HISTORY_FILE)
    predictions = history.get("predictions", [])
    
    if format == "csv":
        df = pd.DataFrame(predictions)
        csv_path = HISTORY_FILE.parent / "predictions_export.csv"
        df.to_csv(csv_path, index=False)
        return FileResponse(
            csv_path,
            media_type="text/csv",
            filename="predictions_export.csv"
        )
    else:
        return JSONResponse(content={"predictions": predictions})

def _save_prediction_history(predictions: List[Dict]):
    """save predictions to history file in background"""
    history = load_json(HISTORY_FILE)
    if "predictions" not in history:
        history["predictions"] = []
    
    for pred in predictions:
        pred["prediction_time"] = datetime.now().isoformat()
        history["predictions"].append(pred)
    
    # limit history size to avoid huge files
    if len(history["predictions"]) > 10000:
        history["predictions"] = history["predictions"][-10000:]
    
    save_json(history, HISTORY_FILE)

@app.post("/predict", response_model=PredictResponse)
def predict(req: PredictRequest, background_tasks: BackgroundTasks, request: Request):
    """main prediction endpoint - returns failure scores and risk levels"""
    from .validation import validate_prediction_request
    
    # validate input data
    validate_prediction_request([r.model_dump() for r in req.rows])
    
    if not req.rows:
        return {"predictions": [], "summary": None}
    
    start_time = time.time()
    try:
        predictor = get_predictor()
    except ValueError as e:
        logger.error(f"Model loading error: {e}")
        raise HTTPException(status_code=503, detail=str(e))
    
    df = pd.DataFrame([r.model_dump() for r in req.rows])
    out = predictor.predict_df(df)
    
    predictions = []
    risk_counts = {"LOW": 0, "MODERATE": 0, "HIGH": 0, "CRITICAL": 0}
    
    for _, r in out.iterrows():
        score = float(r["failure_score"])
        risk_level, recommendation, priority = get_risk_level(score)
        risk_counts[risk_level] += 1
        
        pred_item = PredictItem(
            equipment_id=r["equipment_id"],
            timestamp=str(r["timestamp"]),
            failure_score=score,
            risk_level=RiskLevel[risk_level],
            recommendation=recommendation,
            maintenance_priority=priority
        )
        predictions.append(pred_item)
        
        # Save to history in background
        background_tasks.add_task(
            _save_prediction_history,
            [{
                "equipment_id": r["equipment_id"],
                "timestamp": str(r["timestamp"]),
                "failure_score": score,
                "risk_level": risk_level,
                "recommendation": recommendation
            }]
        )
    
    # build summary response
    prediction_time = time.time() - start_time
    summary = {
        "total_equipment": len(predictions),
        "risk_distribution": risk_counts,
        "average_failure_score": float(out["failure_score"].mean()),
        "high_risk_count": risk_counts["HIGH"] + risk_counts["CRITICAL"],
        "critical_count": risk_counts["CRITICAL"],
        "processing_time_ms": round(prediction_time * 1000, 2)
    }
    
    # update performance counters
    global _prediction_count, _total_prediction_time
    _prediction_count += 1
    _total_prediction_time += prediction_time
    
    logger.info(f"Prediction completed: {len(predictions)} equipment in {prediction_time:.3f}s")
    
    return PredictResponse(predictions=predictions, summary=summary)

# ============================================================================
# advanced features endpoints
# ============================================================================

# performance tracking variables
_start_time = time.time()
_request_count = 0
_total_response_time = 0.0
_total_prediction_time = 0.0
_prediction_count = 0

@app.get("/advanced/health-score/{equipment_id}", response_model=HealthScoreResponse)
def get_equipment_health_score(equipment_id: str):
    """returns health score for equipment (0-100, higher is better)"""
    history = load_json(HISTORY_FILE)
    predictions = history.get("predictions", [])
    
    # find predictions for this equipment
    equipment_predictions = [
        p for p in predictions 
        if p.get("equipment_id") == equipment_id
    ]
    
    if not equipment_predictions:
        raise HTTPException(
            status_code=404, 
            detail=f"No predictions found for equipment {equipment_id}"
        )
    
    # calculate health score - inverse of failure score
    scores = [p.get("failure_score", 0) for p in equipment_predictions]
    avg_score = np.mean(scores)
    health_score = max(0, min(100, (1 - avg_score) * 100))
    
    # determine trend by comparing recent vs older predictions
    if len(scores) >= 2:
        recent_avg = np.mean(scores[:len(scores)//2])
        older_avg = np.mean(scores[len(scores)//2:])
        if recent_avg < older_avg:
            trend = "improving"
        elif recent_avg > older_avg:
            trend = "deteriorating"
        else:
            trend = "stable"
    else:
        trend = "stable"
    
    # Get current risk level
    current_risk = equipment_predictions[0].get("risk_level", "UNKNOWN")
    
    # Generate recommendations
    recommendations = []
    if health_score < 30:
        recommendations.append("Critical health - Immediate maintenance required")
    elif health_score < 50:
        recommendations.append("Poor health - Schedule maintenance within 7 days")
    elif health_score < 70:
        recommendations.append("Moderate health - Monitor closely and plan maintenance")
    else:
        recommendations.append("Good health - Continue routine monitoring")
    
    if trend == "deteriorating":
        recommendations.append("Health is deteriorating - Investigate root cause")
    elif trend == "improving":
        recommendations.append("Health is improving - Continue current maintenance schedule")
    
    # Parse last prediction time safely
    last_pred_time_str = equipment_predictions[0].get("prediction_time", datetime.now().isoformat())
    try:
        if isinstance(last_pred_time_str, str) and last_pred_time_str != "string":
            last_prediction = datetime.fromisoformat(last_pred_time_str.replace("Z", "+00:00"))
        else:
            last_prediction = datetime.now()
    except (ValueError, AttributeError):
        last_prediction = datetime.now()
    
    return HealthScoreResponse(
        equipment_id=equipment_id,
        health_score=round(health_score, 2),
        risk_level=current_risk,
        trend=trend,
        last_prediction=last_prediction,
        prediction_count=len(equipment_predictions),
        recommendations=recommendations
    )

@app.get("/advanced/time-series/{equipment_id}", response_model=TimeSeriesResponse)
def get_time_series(equipment_id: str, days: int = Query(30, ge=1, le=365)):
    """returns time series data for equipment over last N days"""
    history = load_json(HISTORY_FILE)
    predictions = history.get("predictions", [])
    
    # helper to parse dates safely - handles edge cases
    def safe_parse_date(date_str):
        """parse iso date string, return now() if invalid"""
        if not date_str or date_str == "string" or not isinstance(date_str, str):
            return datetime.now()
        try:
            return datetime.fromisoformat(date_str.replace("Z", "+00:00"))
        except (ValueError, AttributeError):
            return datetime.now()
    
    # Filter by equipment and date range
    cutoff_date = datetime.now() - timedelta(days=days)
    equipment_predictions = []
    for p in predictions:
        if p.get("equipment_id") == equipment_id:
            pred_time = safe_parse_date(p.get("prediction_time"))
            if pred_time >= cutoff_date:
                equipment_predictions.append(p)
    
    if not equipment_predictions:
        raise HTTPException(
            status_code=404,
            detail=f"No predictions found for equipment {equipment_id} in the last {days} days"
        )
    
    # Sort by timestamp
    equipment_predictions.sort(key=lambda x: x.get("prediction_time", ""))
    
    # Create time series points
    data_points = [
        TimeSeriesPoint(
            timestamp=p.get("prediction_time", ""),
            failure_score=p.get("failure_score", 0),
            risk_level=p.get("risk_level", "UNKNOWN")
        )
        for p in equipment_predictions
    ]
    
    scores = [p.get("failure_score", 0) for p in equipment_predictions]
    
    # Determine trend
    if len(scores) >= 3:
        first_third = np.mean(scores[:len(scores)//3])
        last_third = np.mean(scores[-len(scores)//3:])
        if last_third < first_third * 0.9:
            trend = "improving"
        elif last_third > first_third * 1.1:
            trend = "deteriorating"
        else:
            trend = "stable"
    else:
        trend = "stable"
    
    return TimeSeriesResponse(
        equipment_id=equipment_id,
        data_points=data_points,
        trend=trend,
        average_score=float(np.mean(scores)),
        min_score=float(np.min(scores)),
        max_score=float(np.max(scores))
    )

@app.post("/advanced/filter-predictions")
def filter_predictions(filter: FilterRequest):
    """filter predictions by various criteria"""
    history = load_json(HISTORY_FILE)
    predictions = history.get("predictions", [])
    
    # date parsing helper - returns None if invalid
    def safe_parse_date(date_str):
        """parse date string, return None if can't parse"""
        if not date_str or date_str == "string" or not isinstance(date_str, str):
            return None
        try:
            return datetime.fromisoformat(date_str.replace("Z", "+00:00"))
        except (ValueError, AttributeError):
            return None
    
    # Apply filters
    filtered = predictions.copy()
    
    if filter.equipment_ids:
        filtered = [p for p in filtered if p.get("equipment_id") in filter.equipment_ids]
    
    if filter.risk_levels:
        filtered = [p for p in filtered if p.get("risk_level") in filter.risk_levels]
    
    if filter.start_date:
        start = safe_parse_date(filter.start_date)
        if start:
            filtered = [
                p for p in filtered 
                if safe_parse_date(p.get("prediction_time")) and 
                   safe_parse_date(p.get("prediction_time")) >= start
            ]
    
    if filter.end_date:
        end = safe_parse_date(filter.end_date)
        if end:
            filtered = [
                p for p in filtered 
                if safe_parse_date(p.get("prediction_time")) and 
                   safe_parse_date(p.get("prediction_time")) <= end
            ]
    
    if filter.min_score is not None:
        filtered = [p for p in filtered if p.get("failure_score", 0) >= filter.min_score]
    
    if filter.max_score is not None:
        filtered = [p for p in filtered if p.get("failure_score", 1) <= filter.max_score]
    
    # Sort by timestamp (newest first)
    filtered.sort(key=lambda x: x.get("prediction_time", ""), reverse=True)
    
    return {
        "total_matching": len(filtered),
        "predictions": filtered[:1000]  # Limit to 1000 results
    }

@app.get("/advanced/performance", response_model=PerformanceMetrics)
def get_performance_metrics():
    """returns api performance stats"""
    global _request_count, _total_response_time, _total_prediction_time, _prediction_count, _start_time
    
    uptime = time.time() - _start_time
    avg_response_time = (_total_response_time / _request_count * 1000) if _request_count > 0 else 0
    avg_prediction_time = (_total_prediction_time / _prediction_count * 1000) if _prediction_count > 0 else 0
    
    # error rate tracking not implemented yet
    error_rate = 0.0
    
    return PerformanceMetrics(
        total_requests=_request_count,
        average_response_time_ms=round(avg_response_time, 2),
        predictions_count=_prediction_count,
        average_prediction_time_ms=round(avg_prediction_time, 2),
        uptime_seconds=round(uptime, 2),
        error_rate=error_rate
    )

@app.get("/advanced/equipment/ranking")
def get_equipment_ranking(limit: int = Query(10, ge=1, le=100), sort_by: str = Query("health_score", regex="^(health_score|failure_score|prediction_count)$")):
    """rank equipment by health score, failure score, or prediction count"""
    history = load_json(HISTORY_FILE)
    predictions = history.get("predictions", [])
    
    # group predictions by equipment
    equipment_data = {}
    for pred in predictions:
        eq_id = pred.get("equipment_id")
        if eq_id not in equipment_data:
            equipment_data[eq_id] = {
                "equipment_id": eq_id,
                "scores": [],
                "risk_levels": [],
                "prediction_count": 0
            }
        equipment_data[eq_id]["scores"].append(pred.get("failure_score", 0))
        equipment_data[eq_id]["risk_levels"].append(pred.get("risk_level", "UNKNOWN"))
        equipment_data[eq_id]["prediction_count"] += 1
    
    # calculate metrics for each equipment
    rankings = []
    for eq_id, data in equipment_data.items():
        avg_score = np.mean(data["scores"])
        health_score = max(0, min(100, (1 - avg_score) * 100))
        most_common_risk = max(set(data["risk_levels"]), key=data["risk_levels"].count)
        
        rankings.append({
            "equipment_id": eq_id,
            "health_score": round(health_score, 2),
            "average_failure_score": round(avg_score, 6),
            "current_risk_level": most_common_risk,
            "prediction_count": data["prediction_count"]
        })
    
    # sort based on requested field
    if sort_by == "health_score":
        rankings.sort(key=lambda x: x["health_score"], reverse=True)
    elif sort_by == "failure_score":
        rankings.sort(key=lambda x: x["average_failure_score"], reverse=True)
    else:  # prediction_count
        rankings.sort(key=lambda x: x["prediction_count"], reverse=True)
    
    return {
        "total_equipment": len(rankings),
        "sort_by": sort_by,
        "rankings": rankings[:limit]
    }

@app.get("/advanced/search")
def search_equipment(query: str = Query(..., min_length=1), limit: int = Query(10, ge=1, le=100)):
    """search equipment by id - supports partial matching"""
    history = load_json(HISTORY_FILE)
    predictions = history.get("predictions", [])
    
    # get all unique equipment ids
    equipment_ids = set(p.get("equipment_id") for p in predictions)
    
    # filter by query (case insensitive)
    query_lower = query.lower()
    matching = [eq_id for eq_id in equipment_ids if query_lower in eq_id.lower()]
    
    # build results for matching equipment
    results = []
    for eq_id in matching[:limit]:
        eq_predictions = [p for p in predictions if p.get("equipment_id") == eq_id]
        if eq_predictions:
            latest = eq_predictions[0]
            avg_score = np.mean([p.get("failure_score", 0) for p in eq_predictions])
            health_score = max(0, min(100, (1 - avg_score) * 100))
            
            results.append({
                "equipment_id": eq_id,
                "health_score": round(health_score, 2),
                "current_risk_level": latest.get("risk_level", "UNKNOWN"),
                "prediction_count": len(eq_predictions),
                "last_prediction": latest.get("prediction_time")
            })
    
    return {
        "query": query,
        "total_matches": len(matching),
        "results": results
    }

