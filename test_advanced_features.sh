#!/bin/bash
# Test script for advanced features

API_BASE="http://127.0.0.1:8000"

echo "🚀 Testing Advanced Features"
echo "============================"
echo ""

echo "1️⃣ Equipment Health Score..."
curl -s $API_BASE/advanced/health-score/PRESS-12 | python -m json.tool
echo ""
echo ""

echo "2️⃣ Time Series Data..."
curl -s "$API_BASE/advanced/time-series/PRESS-12?days=30" | python -m json.tool | head -30
echo ""
echo ""

echo "3️⃣ Equipment Ranking..."
curl -s "$API_BASE/advanced/equipment/ranking?limit=5&sort_by=health_score" | python -m json.tool
echo ""
echo ""

echo "4️⃣ Search Equipment..."
curl -s "$API_BASE/advanced/search?query=PRESS" | python -m json.tool
echo ""
echo ""

echo "5️⃣ Performance Metrics..."
curl -s $API_BASE/advanced/performance | python -m json.tool
echo ""
echo ""

echo "6️⃣ Filter Predictions..."
curl -s -X POST $API_BASE/advanced/filter-predictions \
  -H "Content-Type: application/json" \
  -d '{
    "risk_levels": ["CRITICAL", "HIGH"],
    "min_score": 0.5
  }' | python -m json.tool | head -30
echo ""
echo ""

echo "✅ All advanced features tested!"
echo ""
echo "📖 View in API docs: $API_BASE/docs"

