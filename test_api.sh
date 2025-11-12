#!/bin/bash
# Local API Testing Script for Smart MES PDM

echo "🧪 Testing Smart MES PDM API"
echo "=============================="
echo ""

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Test 1: Health Check
echo -e "${BLUE}Test 1: Health Check${NC}"
echo "GET http://127.0.0.1:8000/health"
response=$(curl -s -w "\nHTTP Status: %{http_code}" http://127.0.0.1:8000/health)
echo "$response"
echo ""
echo ""

# Test 2: Prediction Endpoint
echo -e "${BLUE}Test 2: Prediction Endpoint${NC}"
echo "POST http://127.0.0.1:8000/predict"
echo "Payload: tests/sample_payload.json"
response=$(curl -s -w "\nHTTP Status: %{http_code}" -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d @tests/sample_payload.json)
echo "$response"
echo ""
echo ""

# Test 3: API Documentation
echo -e "${BLUE}Test 3: API Documentation${NC}"
echo "Swagger UI: http://127.0.0.1:8000/docs"
echo "ReDoc: http://127.0.0.1:8000/redoc"
echo ""

# Test 4: Multiple predictions
echo -e "${BLUE}Test 4: Multiple Equipment Predictions${NC}"
cat << 'EOF' > /tmp/test_multiple.json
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
EOF

response=$(curl -s -w "\nHTTP Status: %{http_code}" -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d @/tmp/test_multiple.json)
echo "$response"
echo ""
echo ""

echo -e "${GREEN}✅ All tests completed!${NC}"
echo ""
echo "📖 API Documentation: http://127.0.0.1:8000/docs"
echo "🔍 Health Check: http://127.0.0.1:8000/health"
echo "🚀 Prediction Endpoint: http://127.0.0.1:8000/predict"

