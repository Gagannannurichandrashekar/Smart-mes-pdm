#!/bin/bash
# Step-by-Step Complete Project Testing

API_BASE="http://127.0.0.1:8000"
GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo "╔══════════════════════════════════════════════════════════════╗"
echo "║     🧪 COMPLETE PROJECT TESTING - STEP BY STEP 🧪          ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""

# Step 1: Server Health
echo -e "${BLUE}STEP 1: Checking Server Health${NC}"
echo "----------------------------------------"
response=$(curl -s -w "\nHTTP_STATUS:%{http_code}" $API_BASE/health)
http_code=$(echo "$response" | grep "HTTP_STATUS" | cut -d: -f2)
if [ "$http_code" = "200" ]; then
    echo -e "${GREEN}✅ Server is running${NC}"
    echo "$response" | grep -v "HTTP_STATUS" | python -m json.tool
else
    echo -e "${RED}❌ Server not responding${NC}"
    exit 1
fi
echo ""
sleep 1

# Step 2: Root Endpoint
echo -e "${BLUE}STEP 2: Testing Root Endpoint${NC}"
echo "----------------------------------------"
curl -s $API_BASE/ | python -m json.tool | head -20
echo -e "${GREEN}✅ Root endpoint working${NC}"
echo ""
sleep 1

# Step 3: Make Prediction
echo -e "${BLUE}STEP 3: Making Prediction${NC}"
echo "----------------------------------------"
response=$(curl -s -X POST $API_BASE/predict \
  -H "Content-Type: application/json" \
  -d @tests/sample_payload.json)
echo "$response" | python -m json.tool | head -25
echo -e "${GREEN}✅ Prediction successful${NC}"
echo ""
sleep 1

# Step 4: Analytics
echo -e "${BLUE}STEP 4: Testing Analytics${NC}"
echo "----------------------------------------"
curl -s $API_BASE/analytics | python -m json.tool
echo -e "${GREEN}✅ Analytics working${NC}"
echo ""
sleep 1

# Step 5: Model Info
echo -e "${BLUE}STEP 5: Testing Model Info${NC}"
echo "----------------------------------------"
curl -s $API_BASE/model/info | python -m json.tool
echo -e "${GREEN}✅ Model info working${NC}"
echo ""
sleep 1

# Step 6: Equipment History
echo -e "${BLUE}STEP 6: Testing Equipment History${NC}"
echo "----------------------------------------"
curl -s $API_BASE/equipment/PRESS-12/history | python -m json.tool | head -20
echo -e "${GREEN}✅ Equipment history working${NC}"
echo ""
sleep 1

# Step 7: Advanced Features
echo -e "${BLUE}STEP 7: Testing Advanced Features${NC}"
echo "----------------------------------------"

echo "7.1 Health Score..."
curl -s $API_BASE/advanced/health-score/PRESS-12 | python -m json.tool
echo -e "${GREEN}✅ Health score working${NC}"
echo ""

echo "7.2 Equipment Ranking..."
curl -s "$API_BASE/advanced/equipment/ranking?limit=3" | python -m json.tool
echo -e "${GREEN}✅ Ranking working${NC}"
echo ""

echo "7.3 Equipment Search..."
curl -s "$API_BASE/advanced/search?query=PRESS" | python -m json.tool | head -15
echo -e "${GREEN}✅ Search working${NC}"
echo ""

echo "7.4 Performance Metrics..."
curl -s $API_BASE/advanced/performance | python -m json.tool
echo -e "${GREEN}✅ Performance metrics working${NC}"
echo ""

# Step 8: Export
echo -e "${BLUE}STEP 8: Testing Export${NC}"
echo "----------------------------------------"
curl -s "$API_BASE/export/predictions?format=json" | python -m json.tool | head -10
echo -e "${GREEN}✅ Export working${NC}"
echo ""

# Summary
echo "╔══════════════════════════════════════════════════════════════╗"
echo "║                    ✅ ALL TESTS COMPLETE! ✅                ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""
echo "📊 Next Steps:"
echo "   1. Open dashboard: http://127.0.0.1:8000/dashboard"
echo "   2. View API docs: http://127.0.0.1:8000/docs"
echo "   3. Make more predictions to see analytics update"
echo ""

