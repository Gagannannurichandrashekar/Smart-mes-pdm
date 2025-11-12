# 📊 How to Make Predictions - Complete Guide

## 🎯 Quick Start

### Method 1: Using the Python Script (Easiest)
```bash
python generate_predictions.py
```

This will automatically generate 50+ realistic predictions across multiple equipment with varying risk levels.

---

### Method 2: Using cURL

#### Single Equipment Prediction:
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
      }
    ]
  }'
```

#### Multiple Equipment Prediction:
```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "rows": [
      {
        "equipment_id": "PRESS-12",
        "timestamp": "2025-01-01T00:00:00Z",
        "runtime_hrs": 100.0,
        "temp_c": 65.0,
        "vibration_rms": 0.4,
        "pressure_bar": 125.0,
        "current_a": 50.0,
        "fault_code": "P0"
      },
      {
        "equipment_id": "PRESS-13",
        "timestamp": "2025-01-01T01:00:00Z",
        "runtime_hrs": 500.0,
        "temp_c": 75.0,
        "vibration_rms": 0.6,
        "pressure_bar": 150.0,
        "current_a": 55.0,
        "fault_code": "P1"
      }
    ]
  }'
```

---

### Method 3: Using Swagger UI (Interactive)

1. Open: `http://127.0.0.1:8000/docs`
2. Find `POST /predict`
3. Click "Try it out"
4. Paste your JSON payload
5. Click "Execute"

---

### Method 4: Using Python Requests

```python
import requests

API_BASE = "http://127.0.0.1:8000"

# Single prediction
payload = {
    "rows": [{
        "equipment_id": "PRESS-12",
        "timestamp": "2025-01-01T00:00:00Z",
        "runtime_hrs": 0.0,
        "temp_c": 61.5,
        "vibration_rms": 0.3,
        "pressure_bar": 117.5,
        "current_a": 48.7,
        "fault_code": "P0"
    }]
}

response = requests.post(f"{API_BASE}/predict", json=payload)
print(response.json())
```

---

## 📋 Data Format

### Required Fields:
- `equipment_id` (string): Unique equipment identifier
- `timestamp` (string): ISO 8601 format (e.g., "2025-01-01T00:00:00Z")
- `runtime_hrs` (float): Equipment runtime in hours
- `temp_c` (float): Temperature in Celsius (-50 to 250)
- `vibration_rms` (float): Vibration RMS value (0 to 150)
- `pressure_bar` (float): Pressure in bar (0 to 500)
- `current_a` (float): Current in amperes (0 to 400)

### Optional Fields:
- `fault_code` (string): Fault code (e.g., "P0", "P1", "P2", "P3")

---

## 🎨 Generating Different Risk Levels

### Low Risk (Healthy Equipment):
```json
{
  "equipment_id": "PRESS-101",
  "timestamp": "2025-01-01T00:00:00Z",
  "runtime_hrs": 100.0,
  "temp_c": 60.0,
  "vibration_rms": 0.3,
  "pressure_bar": 120.0,
  "current_a": 48.0,
  "fault_code": "P0"
}
```

### Moderate Risk:
```json
{
  "equipment_id": "PRESS-102",
  "timestamp": "2025-01-01T00:00:00Z",
  "runtime_hrs": 1000.0,
  "temp_c": 70.0,
  "vibration_rms": 0.5,
  "pressure_bar": 140.0,
  "current_a": 52.0,
  "fault_code": "P1"
}
```

### High Risk:
```json
{
  "equipment_id": "PRESS-103",
  "timestamp": "2025-01-01T00:00:00Z",
  "runtime_hrs": 2000.0,
  "temp_c": 80.0,
  "vibration_rms": 0.7,
  "pressure_bar": 160.0,
  "current_a": 60.0,
  "fault_code": "P2"
}
```

### Critical Risk:
```json
{
  "equipment_id": "PRESS-104",
  "timestamp": "2025-01-01T00:00:00Z",
  "runtime_hrs": 3000.0,
  "temp_c": 90.0,
  "vibration_rms": 0.9,
  "pressure_bar": 180.0,
  "current_a": 70.0,
  "fault_code": "P3"
}
```

---

## 🔄 Batch Predictions

### Generate Many Predictions at Once:
```python
import requests
from datetime import datetime, timedelta
import random

API_BASE = "http://127.0.0.1:8000"

# Generate 20 predictions
rows = []
for i in range(20):
    rows.append({
        "equipment_id": f"PRESS-{100+i}",
        "timestamp": (datetime.now() - timedelta(hours=i)).isoformat() + "Z",
        "runtime_hrs": random.uniform(0, 5000),
        "temp_c": random.uniform(50, 90),
        "vibration_rms": random.uniform(0.2, 1.0),
        "pressure_bar": random.uniform(100, 200),
        "current_a": random.uniform(40, 70),
        "fault_code": random.choice(["P0", "P1", "P2", "P3"])
    })

response = requests.post(f"{API_BASE}/predict", json={"rows": rows})
print(f"Generated {len(rows)} predictions")
print(response.json()["summary"])
```

---

## 📊 View Results

### Check Analytics:
```bash
curl http://127.0.0.1:8000/analytics
```

### View Dashboard:
```
http://127.0.0.1:8000/dashboard
```

### Check Equipment History:
```bash
curl http://127.0.0.1:8000/equipment/PRESS-12/history
```

---

## 💡 Tips

1. **Use the Python script** for quick data generation
2. **Spread predictions over time** for better time series analysis
3. **Vary risk levels** to see different scenarios
4. **Use different equipment IDs** to test multiple equipment
5. **Check dashboard** after making predictions to see updates

---

## 🚀 Quick Command

```bash
# Generate 50+ predictions automatically
python generate_predictions.py

# Then check dashboard
open http://127.0.0.1:8000/dashboard
```

---

**Ready to populate your dashboard with data!**

