# 🧪 Complete Project Testing Guide - Step by Step

## 📋 Testing Checklist

This guide will help you test every feature of the Smart MES PDM project systematically.

---

## Step 1: Verify Server is Running ✅

### Check Server Status
```bash
curl http://127.0.0.1:8000/health
```

**Expected:** `{"status": "ok", "model_loaded": true, "timestamp": "..."}`

### Check Root Endpoint
```bash
curl http://127.0.0.1:8000/
```

**Expected:** API information with all endpoints listed

---

## Step 2: Test Core Prediction Endpoint ✅

### Make a Single Prediction
```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d @tests/sample_payload.json
```

**Expected:**
- Response with `predictions` array
- Each prediction has: `equipment_id`, `timestamp`, `failure_score`, `risk_level`, `recommendation`, `maintenance_priority`
- Summary with risk distribution

### Make Multiple Predictions
```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "rows": [
      {
        "equipment_id": "PRESS-12",
        "timestamp": "2025-01-01T00:00:00Z",
        "runtime_hrs": 0.0,
        "temp_c": 61.5,
        "vibration_rms": 0.3,
        "pressure_bar": 117.5,
        "current_a": 48.7,
        "fault_code": "P0"
      },
      {
        "equipment_id": "PRESS-13",
        "timestamp": "2025-01-01T01:00:00Z",
        "runtime_hrs": 500.0,
        "temp_c": 75.0,
        "vibration_rms": 0.5,
        "pressure_bar": 150.0,
        "current_a": 55.0,
        "fault_code": "P1"
      }
    ]
  }'
```

**Expected:** Multiple predictions with different risk levels

---

## Step 3: Test Analytics Endpoint ✅

```bash
curl http://127.0.0.1:8000/analytics
```

**Expected:**
- `total_predictions`: Number
- `risk_distribution`: Object with LOW, MODERATE, HIGH, CRITICAL counts
- `average_failure_score`: Float
- `high_risk_count`: Number
- `equipment_count`: Number
- `predictions_by_equipment`: Object

---

## Step 4: Test Model Info Endpoint ✅

```bash
curl http://127.0.0.1:8000/model/info
```

**Expected:**
- `version`: "0.1.0"
- `model_type`: String
- `performance_metrics`: Object
- `feature_count`: Number
- `features`: Array

---

## Step 5: Test Equipment History ✅

```bash
curl http://127.0.0.1:8000/equipment/PRESS-12/history
```

**Expected:**
- `equipment_id`: String
- `total_predictions`: Number
- `average_failure_score`: Float
- `current_risk_level`: String
- `trend`: String
- `history`: Array of predictions

---

## Step 6: Test Export Functionality ✅

### Export as JSON
```bash
curl http://127.0.0.1:8000/export/predictions?format=json
```

**Expected:** JSON array of predictions

### Export as CSV
```bash
curl http://127.0.0.1:8000/export/predictions?format=csv -o predictions.csv
```

**Expected:** CSV file downloaded

---

## Step 7: Test Advanced Features ✅

### 7.1 Equipment Health Score
```bash
curl http://127.0.0.1:8000/advanced/health-score/PRESS-12
```

**Expected:**
- `health_score`: 0-100
- `risk_level`: String
- `trend`: String
- `recommendations`: Array

### 7.2 Time Series Analytics
```bash
curl "http://127.0.0.1:8000/advanced/time-series/PRESS-12?days=30"
```

**Expected:**
- `data_points`: Array
- `trend`: String
- `average_score`: Float
- `min_score`: Float
- `max_score`: Float

### 7.3 Equipment Ranking
```bash
curl "http://127.0.0.1:8000/advanced/equipment/ranking?limit=5&sort_by=health_score"
```

**Expected:**
- `total_equipment`: Number
- `sort_by`: String
- `rankings`: Array of equipment with scores

### 7.4 Equipment Search
```bash
curl "http://127.0.0.1:8000/advanced/search?query=PRESS&limit=10"
```

**Expected:**
- `query`: String
- `total_matches`: Number
- `results`: Array of matching equipment

### 7.5 Advanced Filtering
```bash
curl -X POST http://127.0.0.1:8000/advanced/filter-predictions \
  -H "Content-Type: application/json" \
  -d '{
    "risk_levels": ["CRITICAL", "HIGH"],
    "min_score": 0.5
  }'
```

**Expected:**
- `total_matching`: Number
- `predictions`: Filtered array

### 7.6 Performance Metrics
```bash
curl http://127.0.0.1:8000/advanced/performance
```

**Expected:**
- `total_requests`: Number
- `average_response_time_ms`: Float
- `predictions_count`: Number
- `uptime_seconds`: Float

---

## Step 8: Test Dashboard ✅

### Open in Browser
```
http://127.0.0.1:8000/dashboard
```

**Expected:**
- Dashboard loads
- Statistics cards display
- Charts render (Risk Distribution, Equipment Predictions)
- Equipment list shows
- Auto-refresh works

---

## Step 9: Test API Documentation ✅

### Swagger UI
```
http://127.0.0.1:8000/docs
```

**Expected:**
- All endpoints listed
- Can test endpoints interactively
- Request/response schemas visible

### ReDoc
```
http://127.0.0.1:8000/redoc
```

**Expected:** Alternative documentation view

---

## Step 10: Integration Test ✅

### Complete Workflow
1. Make predictions → Check analytics → View history → Export data

```bash
# 1. Make prediction
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d @tests/sample_payload.json

# 2. Check analytics
curl http://127.0.0.1:8000/analytics

# 3. View equipment history
curl http://127.0.0.1:8000/equipment/PRESS-12/history

# 4. Get health score
curl http://127.0.0.1:8000/advanced/health-score/PRESS-12

# 5. Export data
curl http://127.0.0.1:8000/export/predictions?format=json
```

---

## 🎯 Success Criteria

All tests should:
- ✅ Return 200 status codes (or appropriate status)
- ✅ Return valid JSON responses
- ✅ Include expected fields
- ✅ Handle errors gracefully

---

## 🐛 Troubleshooting

### Server Not Running
```bash
uvicorn api.app:app --reload --port 8000
```

### Model Not Found
```bash
make train-sklearn
```

### Import Errors
```bash
pip install -r requirements.txt
```

---

## 📊 Test Summary

After completing all steps, you should have verified:
- ✅ 9 Core endpoints
- ✅ 6 Advanced endpoints
- ✅ Dashboard functionality
- ✅ API documentation
- ✅ Data export
- ✅ Integration workflow

---

**Ready to start testing? Let's go step by step!**

