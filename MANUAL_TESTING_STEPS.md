# 🧪 Manual Testing Steps - Interactive Guide

Follow these steps to manually test your project in the browser and via API.

---

## ✅ Step 1: Verify Server is Running

### In Terminal:
```bash
curl http://127.0.0.1:8000/health
```

**Expected Result:**
```json
{
    "status": "ok",
    "model_loaded": true,
    "timestamp": "2025-11-11T..."
}
```

**✅ If you see this, server is running!**

---

## ✅ Step 2: Test Root Endpoint

### In Browser:
Open: `http://127.0.0.1:8000/`

**Expected:** JSON showing all available endpoints including advanced features

### In Terminal:
```bash
curl http://127.0.0.1:8000/ | python -m json.tool
```

**✅ Check:** You should see all endpoints listed, including the new "advanced" section

---

## ✅ Step 3: Test API Documentation

### In Browser:
Open: `http://127.0.0.1:8000/docs`

**What to Check:**
1. ✅ Swagger UI loads
2. ✅ All endpoints are visible
3. ✅ Can expand each endpoint
4. ✅ Can see request/response schemas
5. ✅ Can click "Try it out" on any endpoint

### Test an Endpoint in Swagger:
1. Find `GET /health`
2. Click "Try it out"
3. Click "Execute"
4. ✅ Should see 200 response with health status

---

## ✅ Step 4: Make a Prediction

### In Swagger UI:
1. Find `POST /predict`
2. Click "Try it out"
3. Use this sample payload:
```json
{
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
    }
  ]
}
```
4. Click "Execute"
5. ✅ Should see response with:
   - `predictions` array
   - Each prediction has: `equipment_id`, `failure_score`, `risk_level`, `recommendation`
   - `summary` with risk distribution

### In Terminal:
```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d @tests/sample_payload.json | python -m json.tool
```

---

## ✅ Step 5: View Analytics

### In Browser:
Open: `http://127.0.0.1:8000/analytics`

**Expected:** JSON with:
- `total_predictions`
- `risk_distribution` (LOW, MODERATE, HIGH, CRITICAL counts)
- `average_failure_score`
- `high_risk_count`
- `equipment_count`
- `predictions_by_equipment`

### In Terminal:
```bash
curl http://127.0.0.1:8000/analytics | python -m json.tool
```

**✅ Check:** Numbers should match your predictions

---

## ✅ Step 6: Test Dashboard

### In Browser:
Open: `http://127.0.0.1:8000/dashboard`

**What to Check:**
1. ✅ Dashboard loads with purple gradient background
2. ✅ Header shows "Smart MES PDM Dashboard"
3. ✅ Four statistics cards at top:
   - Total Predictions
   - Equipment Monitored
   - High Risk Equipment
   - Avg Failure Score
4. ✅ Two charts:
   - Risk Distribution (donut chart)
   - Equipment Predictions (bar chart)
5. ✅ Equipment list at bottom
6. ✅ Click "Refresh Data" button - should update

**✅ If all visible, dashboard is working!**

---

## ✅ Step 7: Test Equipment History

### In Browser:
Open: `http://127.0.0.1:8000/equipment/PRESS-12/history`

**Expected:** JSON with:
- `equipment_id`
- `total_predictions`
- `average_failure_score`
- `current_risk_level`
- `trend` (stable/improving/deteriorating)
- `history` array

### In Terminal:
```bash
curl http://127.0.0.1:8000/equipment/PRESS-12/history | python -m json.tool
```

**✅ Check:** Should show all predictions for PRESS-12

---

## ✅ Step 8: Test Advanced Features

### 8.1 Health Score
**In Browser:** `http://127.0.0.1:8000/advanced/health-score/PRESS-12`

**Expected:**
- `health_score`: 0-100 number
- `risk_level`: String
- `trend`: String
- `recommendations`: Array

**✅ Check:** Health score should be calculated correctly

### 8.2 Equipment Ranking
**In Browser:** `http://127.0.0.1:8000/advanced/equipment/ranking?limit=5`

**Expected:**
- `total_equipment`: Number
- `rankings`: Array sorted by health score

**✅ Check:** Equipment should be ranked from best to worst health

### 8.3 Equipment Search
**In Browser:** `http://127.0.0.1:8000/advanced/search?query=PRESS`

**Expected:**
- `query`: "PRESS"
- `total_matches`: Number
- `results`: Array of matching equipment

**✅ Check:** Should find all equipment with "PRESS" in name

### 8.4 Time Series
**In Browser:** `http://127.0.0.1:8000/advanced/time-series/PRESS-12?days=30`

**Expected:**
- `data_points`: Array of time series points
- `trend`: String
- `average_score`, `min_score`, `max_score`

**✅ Check:** Should show historical data points

### 8.5 Performance Metrics
**In Browser:** `http://127.0.0.1:8000/advanced/performance`

**Expected:**
- `total_requests`: Number
- `average_response_time_ms`: Float
- `uptime_seconds`: Float

**✅ Check:** Should show current performance stats

---

## ✅ Step 9: Test Export

### In Browser:
Open: `http://127.0.0.1:8000/export/predictions?format=json`

**Expected:** JSON array of all predictions

### CSV Export:
Open: `http://127.0.0.1:8000/export/predictions?format=csv`

**Expected:** CSV file should download

**✅ Check:** Data should be exportable

---

## ✅ Step 10: Complete Workflow Test

### Test the Complete Flow:

1. **Make Multiple Predictions:**
```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "rows": [
      {
        "equipment_id": "PRESS-20",
        "timestamp": "2025-01-01T00:00:00Z",
        "runtime_hrs": 1000.0,
        "temp_c": 80.0,
        "vibration_rms": 0.7,
        "pressure_bar": 160.0,
        "current_a": 60.0,
        "fault_code": "P2"
      }
    ]
  }'
```

2. **Check Analytics Updated:**
```bash
curl http://127.0.0.1:8000/analytics | python -m json.tool
```
✅ Should show new equipment and updated counts

3. **View Dashboard:**
Refresh: `http://127.0.0.1:8000/dashboard`
✅ Charts should update with new data

4. **Get Health Score:**
```bash
curl http://127.0.0.1:8000/advanced/health-score/PRESS-20
```
✅ Should calculate health score for new equipment

5. **Check Ranking:**
```bash
curl "http://127.0.0.1:8000/advanced/equipment/ranking?limit=10"
```
✅ New equipment should appear in ranking

---

## 🎯 Testing Checklist

- [ ] Server health check works
- [ ] Root endpoint shows all endpoints
- [ ] API documentation loads (Swagger UI)
- [ ] Can make predictions via API
- [ ] Predictions include risk levels and recommendations
- [ ] Analytics endpoint returns statistics
- [ ] Dashboard loads and displays charts
- [ ] Equipment history shows predictions
- [ ] Health score calculates correctly
- [ ] Equipment ranking works
- [ ] Search finds equipment
- [ ] Time series returns data
- [ ] Performance metrics available
- [ ] Export works (JSON and CSV)
- [ ] All endpoints in Swagger UI are testable

---

## 🐛 If Something Doesn't Work

### Server Not Running:
```bash
uvicorn api.app:app --reload --port 8000
```

### Model Not Found:
```bash
make train-sklearn
```

### Import Errors:
```bash
pip install -r requirements.txt
```

### Check Logs:
Look at the terminal where server is running for error messages

---

## 📊 Success Indicators

✅ **All endpoints return 200 status**
✅ **JSON responses are valid**
✅ **Dashboard displays correctly**
✅ **Charts render with data**
✅ **No errors in browser console**
✅ **Predictions are saved to history**
✅ **Analytics update after new predictions**

---

**🎉 If all steps pass, your project is fully functional!**

