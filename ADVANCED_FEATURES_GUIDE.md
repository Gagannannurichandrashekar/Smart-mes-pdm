# 🚀 Advanced Features Guide

## ✅ All Existing Features Preserved
**No breaking changes!** All original endpoints work exactly as before.

---

## 🆕 New Advanced Endpoints

### 1. **Equipment Health Score** ⭐⭐⭐
**Endpoint:** `GET /advanced/health-score/{equipment_id}`

Get a comprehensive health score (0-100) for equipment.

**Example:**
```bash
curl http://127.0.0.1:8000/advanced/health-score/PRESS-12
```

**Response:**
```json
{
  "equipment_id": "PRESS-12",
  "health_score": 99.99,
  "risk_level": "LOW",
  "trend": "stable",
  "last_prediction": "2025-11-11T18:57:09.977228",
  "prediction_count": 2,
  "recommendations": [
    "Good health - Continue routine monitoring"
  ]
}
```

**Features:**
- Health score 0-100 (higher = better)
- Trend analysis (improving/stable/deteriorating)
- Actionable recommendations
- Based on historical predictions

---

### 2. **Time Series Analytics** ⭐⭐⭐
**Endpoint:** `GET /advanced/time-series/{equipment_id}?days=30`

Get time series data for equipment over specified days.

**Example:**
```bash
curl "http://127.0.0.1:8000/advanced/time-series/PRESS-12?days=30"
```

**Parameters:**
- `days`: Number of days to look back (1-365, default: 30)

**Response:**
```json
{
  "equipment_id": "PRESS-12",
  "data_points": [
    {
      "timestamp": "2025-11-11T18:57:09.977228",
      "failure_score": 0.000000669,
      "risk_level": "LOW"
    }
  ],
  "trend": "stable",
  "average_score": 0.000000669,
  "min_score": 0.000000669,
  "max_score": 0.000000669
}
```

**Use Cases:**
- Plot failure scores over time
- Identify trends
- Historical analysis

---

### 3. **Advanced Filtering** ⭐⭐
**Endpoint:** `POST /advanced/filter-predictions`

Filter predictions with multiple criteria.

**Example:**
```bash
curl -X POST http://127.0.0.1:8000/advanced/filter-predictions \
  -H "Content-Type: application/json" \
  -d '{
    "equipment_ids": ["PRESS-12", "PRESS-13"],
    "risk_levels": ["CRITICAL", "HIGH"],
    "min_score": 0.5,
    "start_date": "2025-11-01T00:00:00",
    "end_date": "2025-11-11T23:59:59"
  }'
```

**Filter Options:**
- `equipment_ids`: List of equipment IDs
- `risk_levels`: List of risk levels (LOW, MODERATE, HIGH, CRITICAL)
- `start_date`: ISO format start date
- `end_date`: ISO format end date
- `min_score`: Minimum failure score
- `max_score`: Maximum failure score

**Response:**
```json
{
  "total_matching": 2,
  "predictions": [...]
}
```

---

### 4. **Performance Metrics** ⭐⭐
**Endpoint:** `GET /advanced/performance`

Get API performance statistics.

**Example:**
```bash
curl http://127.0.0.1:8000/advanced/performance
```

**Response:**
```json
{
  "total_requests": 10,
  "average_response_time_ms": 45.2,
  "predictions_count": 6,
  "average_prediction_time_ms": 120.5,
  "uptime_seconds": 3600.0,
  "error_rate": 0.0
}
```

**Metrics:**
- Total API requests
- Average response time
- Prediction count and timing
- System uptime
- Error rate

---

### 5. **Equipment Ranking** ⭐⭐⭐
**Endpoint:** `GET /advanced/equipment/ranking?limit=10&sort_by=health_score`

Get equipment ranked by various metrics.

**Example:**
```bash
curl "http://127.0.0.1:8000/advanced/equipment/ranking?limit=5&sort_by=health_score"
```

**Parameters:**
- `limit`: Number of results (1-100, default: 10)
- `sort_by`: Sort by `health_score`, `failure_score`, or `prediction_count`

**Response:**
```json
{
  "total_equipment": 5,
  "sort_by": "health_score",
  "rankings": [
    {
      "equipment_id": "PRESS-12",
      "health_score": 99.99,
      "average_failure_score": 0.000001,
      "current_risk_level": "LOW",
      "prediction_count": 2
    }
  ]
}
```

**Use Cases:**
- Identify best/worst performing equipment
- Prioritize maintenance
- Compare equipment health

---

### 6. **Equipment Search** ⭐⭐
**Endpoint:** `GET /advanced/search?query=PRESS&limit=10`

Search for equipment by ID (partial matching).

**Example:**
```bash
curl "http://127.0.0.1:8000/advanced/search?query=PRESS&limit=10"
```

**Parameters:**
- `query`: Search term (required, min 1 character)
- `limit`: Max results (1-100, default: 10)

**Response:**
```json
{
  "query": "PRESS",
  "total_matches": 5,
  "results": [
    {
      "equipment_id": "PRESS-12",
      "health_score": 99.99,
      "current_risk_level": "LOW",
      "prediction_count": 2,
      "last_prediction": "2025-11-11T18:57:09.977228"
    }
  ]
}
```

**Features:**
- Case-insensitive search
- Partial matching
- Returns health scores and risk levels

---

## 🧪 Testing All Advanced Features

Run the test script:
```bash
bash test_advanced_features.sh
```

Or test individually:
```bash
# Health score
curl http://127.0.0.1:8000/advanced/health-score/PRESS-12

# Time series
curl "http://127.0.0.1:8000/advanced/time-series/PRESS-12?days=30"

# Ranking
curl "http://127.0.0.1:8000/advanced/equipment/ranking?limit=5"

# Search
curl "http://127.0.0.1:8000/advanced/search?query=PRESS"

# Performance
curl http://127.0.0.1:8000/advanced/performance
```

---

## 📊 Integration Examples

### Python Example:
```python
import requests

# Get health score
response = requests.get("http://127.0.0.1:8000/advanced/health-score/PRESS-12")
health = response.json()
print(f"Health Score: {health['health_score']}")

# Get ranking
response = requests.get(
    "http://127.0.0.1:8000/advanced/equipment/ranking",
    params={"limit": 5, "sort_by": "health_score"}
)
rankings = response.json()
```

### JavaScript Example:
```javascript
// Get health score
fetch('http://127.0.0.1:8000/advanced/health-score/PRESS-12')
  .then(res => res.json())
  .then(data => console.log(`Health: ${data.health_score}`));

// Search equipment
fetch('http://127.0.0.1:8000/advanced/search?query=PRESS')
  .then(res => res.json())
  .then(data => console.log(data.results));
```

---

## 🎯 Use Cases

1. **Maintenance Prioritization**
   - Use equipment ranking to identify critical equipment
   - Health scores help prioritize maintenance schedules

2. **Trend Analysis**
   - Time series data for identifying deteriorating equipment
   - Track improvements after maintenance

3. **Advanced Reporting**
   - Filter predictions for specific reports
   - Export filtered data for analysis

4. **Performance Monitoring**
   - Track API performance
   - Monitor system health

5. **Equipment Discovery**
   - Search for equipment quickly
   - Find equipment by partial name

---

## ✅ Backward Compatibility

**All existing endpoints work exactly as before:**
- ✅ `/predict` - Unchanged
- ✅ `/analytics` - Unchanged
- ✅ `/equipment/{id}/history` - Unchanged
- ✅ `/dashboard` - Unchanged
- ✅ All other endpoints - Unchanged

**New features are additive only!**

---

## 📖 API Documentation

View all endpoints (including advanced) in Swagger UI:
```
http://127.0.0.1:8000/docs
```

---

**🎉 Your project now has advanced analytics and monitoring capabilities!**

