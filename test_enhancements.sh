#!/bin/bash
# Test script for all new enhancements

API_BASE="http://127.0.0.1:8000"

echo "🧪 Testing Smart MES PDM Enhancements"
echo "======================================"
echo ""

echo "1️⃣ Testing Enhanced Prediction Endpoint..."
curl -s -X POST $API_BASE/predict \
  -H "Content-Type: application/json" \
  -d @tests/sample_payload.json | python -m json.tool | head -30
echo ""
echo ""

echo "2️⃣ Testing Analytics Endpoint..."
curl -s $API_BASE/analytics | python -m json.tool
echo ""
echo ""

echo "3️⃣ Testing Model Info Endpoint..."
curl -s $API_BASE/model/info | python -m json.tool
echo ""
echo ""

echo "4️⃣ Testing Equipment History (after making predictions)..."
curl -s $API_BASE/equipment/PRESS-12/history | python -m json.tool | head -20
echo ""
echo ""

echo "5️⃣ Testing Health Check..."
curl -s $API_BASE/health | python -m json.tool
echo ""
echo ""

echo "✅ All tests completed!"
echo ""
echo "📊 Dashboard: $API_BASE/dashboard"
echo "📖 API Docs: $API_BASE/docs"

