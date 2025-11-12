# 🌐 Smart MES PDM API - Endpoints Guide

## Base URL
```
http://127.0.0.1:8000
```

---

## 📋 Available Endpoints

### 1. Root Endpoint (API Information)
```http
GET /
```

**Response:**
```json
{
    "name": "Smart MES PDM API",
    "version": "0.1.0",
    "description": "Predictive Maintenance API for Automotive Industry",
    "endpoints": {
        "health": "/health",
        "predict": "/predict",
        "docs": "/docs",
        "redoc": "/redoc"
    },
    "status": "running",
    "documentation": "/docs"
}
```

**Purpose:** Provides API information and available endpoints.

---

### 2. Health Check
```http
GET /health
```

**Response:**
```json
{
    "status": "ok"
}
```

**Purpose:** Check if the API is running and healthy.

**Example:**
```bash
curl http://127.0.0.1:8000/health
```

---

### 3. Predict Failure
```http
POST /predict
Content-Type: application/json
```

**Request Body:**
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

**Response:**
```json
{
    "predictions": [
        {
            "equipment_id": "PRESS-12",
            "timestamp": "2025-01-01 00:00:00+00:00",
            "failure_score": 0.000000669
        }
    ]
}
```

**Purpose:** Get failure predictions for equipment.

**Example:**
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

**Failure Score Interpretation:**
- `0.0 - 0.1` (0-10%): **LOW RISK** - Normal operation
- `0.1 - 0.5` (10-50%): **MODERATE RISK** - Monitor closely
- `0.5 - 0.8` (50-80%): **HIGH RISK** - Schedule maintenance
- `0.8 - 1.0` (80-100%): **CRITICAL RISK** - Immediate action required

---

### 4. API Documentation (Swagger UI)
```http
GET /docs
```

**Purpose:** Interactive API documentation where you can test endpoints directly.

**Access:** Open in browser: `http://127.0.0.1:8000/docs`

**Features:**
- ✅ Try out endpoints directly
- ✅ View request/response schemas
- ✅ See example requests
- ✅ Test with different payloads

---

### 5. API Documentation (ReDoc)
```http
GET /redoc
```

**Purpose:** Alternative documentation format.

**Access:** Open in browser: `http://127.0.0.1:8000/redoc`

**Features:**
- ✅ Clean documentation format
- ✅ Detailed API specifications
- ✅ Request/response examples

---

## 🔄 Multiple Equipment Predictions

You can predict failures for multiple equipment in a single request:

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
        },
        {
            "equipment_id": "PRESS-13",
            "timestamp": "2025-01-01T01:00:00Z",
            "runtime_hrs": 100.5,
            "temp_c": 75.2,
            "vibration_rms": 0.8,
            "pressure_bar": 125.0,
            "current_a": 52.3,
            "fault_code": "P1"
        }
    ]
}
```

**Response:**
```json
{
    "predictions": [
        {
            "equipment_id": "PRESS-12",
            "timestamp": "2025-01-01 00:00:00+00:00",
            "failure_score": 0.000000669
        },
        {
            "equipment_id": "PRESS-13",
            "timestamp": "2025-01-01 01:00:00+00:00",
            "failure_score": 0.842420956
        }
    ]
}
```

---

## 📊 Request Parameters

### Equipment Row Fields

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `equipment_id` | string | Yes | Unique equipment identifier |
| `timestamp` | string | Yes | ISO 8601 timestamp |
| `runtime_hrs` | float | Yes | Equipment runtime in hours |
| `temp_c` | float | Yes | Temperature in Celsius |
| `vibration_rms` | float | Yes | Vibration RMS value |
| `pressure_bar` | float | Yes | Pressure in bar |
| `current_a` | float | Yes | Current in amperes |
| `fault_code` | string | Optional | Fault code (e.g., "P0", "P1") |

---

## 🧪 Testing Examples

### Using curl
```bash
# Health check
curl http://127.0.0.1:8000/health

# Root endpoint
curl http://127.0.0.1:8000/

# Prediction
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d @tests/sample_payload.json
```

### Using Python
```python
import requests

# Health check
response = requests.get("http://127.0.0.1:8000/health")
print(response.json())

# Prediction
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
response = requests.post("http://127.0.0.1:8000/predict", json=payload)
print(response.json())
```

### Using JavaScript
```javascript
// Health check
fetch('http://127.0.0.1:8000/health')
  .then(res => res.json())
  .then(data => console.log(data));

// Prediction
fetch('http://127.0.0.1:8000/predict', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    rows: [{
      equipment_id: "PRESS-12",
      timestamp: "2025-01-01T00:00:00Z",
      runtime_hrs: 0.0,
      temp_c: 61.5,
      vibration_rms: 0.3,
      pressure_bar: 117.5,
      current_a: 48.7,
      fault_code: "P0"
    }]
  })
})
  .then(res => res.json())
  .then(data => console.log(data));
```

---

## ✅ Status Codes

| Code | Description |
|------|-------------|
| 200 | Success |
| 404 | Not Found |
| 503 | Service Unavailable (model not loaded) |

---

## 🎯 Quick Links

- **API Docs (Swagger):** http://127.0.0.1:8000/docs
- **API Docs (ReDoc):** http://127.0.0.1:8000/redoc
- **Health Check:** http://127.0.0.1:8000/health
- **Root Endpoint:** http://127.0.0.1:8000/

---

**🎉 Your API is fully functional and ready to use!**

