#!/bin/bash
# Generate test predictions to populate the dashboard

API_BASE="http://127.0.0.1:8000"

echo "🧪 Generating test predictions for dashboard..."
echo ""

# Test 1: Low risk equipment
echo "1. Adding LOW risk prediction..."
curl -s -X POST $API_BASE/predict \
  -H "Content-Type: application/json" \
  -d '{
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
  }' > /dev/null

# Test 2: Moderate risk equipment
echo "2. Adding MODERATE risk prediction..."
curl -s -X POST $API_BASE/predict \
  -H "Content-Type: application/json" \
  -d '{
    "rows": [{
      "equipment_id": "PRESS-13",
      "timestamp": "2025-01-01T01:00:00Z",
      "runtime_hrs": 500.0,
      "temp_c": 75.0,
      "vibration_rms": 0.5,
      "pressure_bar": 150.0,
      "current_a": 55.0,
      "fault_code": "P1"
    }]
  }' > /dev/null

# Test 3: High risk equipment
echo "3. Adding HIGH risk prediction..."
curl -s -X POST $API_BASE/predict \
  -H "Content-Type: application/json" \
  -d '{
    "rows": [{
      "equipment_id": "PRESS-14",
      "timestamp": "2025-01-01T02:00:00Z",
      "runtime_hrs": 2000.0,
      "temp_c": 85.0,
      "vibration_rms": 0.8,
      "pressure_bar": 180.0,
      "current_a": 65.0,
      "fault_code": "P2"
    }]
  }' > /dev/null

# Test 4: Multiple equipment at once
echo "4. Adding multiple equipment predictions..."
curl -s -X POST $API_BASE/predict \
  -H "Content-Type: application/json" \
  -d '{
    "rows": [
      {
        "equipment_id": "PRESS-15",
        "timestamp": "2025-01-01T03:00:00Z",
        "runtime_hrs": 100.0,
        "temp_c": 70.0,
        "vibration_rms": 0.4,
        "pressure_bar": 130.0,
        "current_a": 50.0,
        "fault_code": "P0"
      },
      {
        "equipment_id": "PRESS-16",
        "timestamp": "2025-01-01T04:00:00Z",
        "runtime_hrs": 1500.0,
        "temp_c": 80.0,
        "vibration_rms": 0.7,
        "pressure_bar": 170.0,
        "current_a": 60.0,
        "fault_code": "P1"
      }
    ]
  }' > /dev/null

echo ""
echo "✅ Test predictions generated!"
echo ""
echo "🔄 Refresh your dashboard to see the updated data:"
echo "   http://127.0.0.1:8000/dashboard"
echo ""
echo "📊 View analytics:"
echo "   curl $API_BASE/analytics | python -m json.tool"

