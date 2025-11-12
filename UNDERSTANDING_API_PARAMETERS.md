# 📖 Understanding API Parameters

## ✅ "No Parameters" - What It Means

### For `/health` Endpoint:
**"No parameters" is CORRECT and NORMAL!**

This means:
- ✅ The endpoint doesn't need any input from you
- ✅ It automatically checks system health
- ✅ Just click "Execute" - no data needed
- ✅ It returns health information automatically

**This is how health check endpoints work!**

---

## 🔍 Different Types of Endpoints

### 1. **Endpoints WITHOUT Parameters** (No Input Needed)

These endpoints work without any input:

#### `GET /health`
- **Parameters:** None
- **What it does:** Checks if server and model are working
- **How to use:** Just click "Execute"
- **Returns:** System health status

#### `GET /` (Root)
- **Parameters:** None
- **What it does:** Shows API information
- **How to use:** Just click "Execute"
- **Returns:** List of all endpoints

#### `GET /analytics`
- **Parameters:** None
- **What it does:** Shows analytics from stored predictions
- **How to use:** Just click "Execute"
- **Returns:** Statistics and analytics

#### `GET /model/info`
- **Parameters:** None
- **What it does:** Shows model information
- **How to use:** Just click "Execute"
- **Returns:** Model details

---

### 2. **Endpoints WITH Path Parameters** (ID in URL)

These need an ID in the URL:

#### `GET /equipment/{equipment_id}/history`
- **Parameters:** `equipment_id` (in the URL path)
- **Example:** `/equipment/PRESS-12/history`
- **How to use:** 
  1. Click "Try it out"
  2. Enter equipment ID: `PRESS-12`
  3. Click "Execute"

#### `GET /advanced/health-score/{equipment_id}`
- **Parameters:** `equipment_id` (in the URL path)
- **Example:** `/advanced/health-score/PRESS-12`
- **How to use:**
  1. Click "Try it out"
  2. Enter equipment ID: `PRESS-12`
  3. Click "Execute"

#### `GET /advanced/time-series/{equipment_id}`
- **Parameters:** 
  - `equipment_id` (in URL path)
  - `days` (query parameter, optional, default: 30)
- **How to use:**
  1. Click "Try it out"
  2. Enter equipment ID: `PRESS-12`
  3. Optionally set days: `30`
  4. Click "Execute"

---

### 3. **Endpoints WITH Query Parameters** (Options in URL)

These have optional parameters:

#### `GET /advanced/equipment/ranking`
- **Parameters:**
  - `limit` (query parameter, optional, default: 10)
  - `sort_by` (query parameter, optional, default: "health_score")
- **How to use:**
  1. Click "Try it out"
  2. Set limit: `10` (or leave default)
  3. Set sort_by: `health_score` (or `failure_score`, `prediction_count`)
  4. Click "Execute"

#### `GET /advanced/search`
- **Parameters:**
  - `query` (query parameter, **required**)
  - `limit` (query parameter, optional, default: 10)
- **How to use:**
  1. Click "Try it out"
  2. Enter query: `PRESS` (required)
  3. Set limit: `10` (optional)
  4. Click "Execute"

#### `GET /export/predictions`
- **Parameters:**
  - `format` (query parameter, optional, default: "json")
- **How to use:**
  1. Click "Try it out"
  2. Set format: `json` or `csv`
  3. Click "Execute"

---

### 4. **Endpoints WITH Request Body** (JSON Data Needed)

These need data in the request body:

#### `POST /predict`
- **Parameters:** Request body (JSON)
- **Required:** `rows` array with equipment data
- **How to use:**
  1. Click "Try it out"
  2. Click in the request body box
  3. Paste or type JSON:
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

#### `POST /advanced/filter-predictions`
- **Parameters:** Request body (JSON)
- **Optional fields:**
  - `equipment_ids`: Array of equipment IDs
  - `risk_levels`: Array of risk levels
  - `start_date`: ISO date string
  - `end_date`: ISO date string
  - `min_score`: Number
  - `max_score`: Number
- **How to use:**
  1. Click "Try it out"
  2. Enter JSON with filter criteria
  3. Click "Execute"

---

## 🎯 Quick Reference

### No Parameters Needed:
- ✅ `GET /health` - Just execute
- ✅ `GET /` - Just execute
- ✅ `GET /analytics` - Just execute
- ✅ `GET /model/info` - Just execute
- ✅ `GET /dashboard` - Open in browser

### Path Parameters (ID in URL):
- `GET /equipment/{equipment_id}/history` - Enter equipment ID
- `GET /advanced/health-score/{equipment_id}` - Enter equipment ID
- `GET /advanced/time-series/{equipment_id}` - Enter equipment ID + optional days

### Query Parameters (Options):
- `GET /advanced/equipment/ranking` - Optional: limit, sort_by
- `GET /advanced/search` - Required: query, Optional: limit
- `GET /export/predictions` - Optional: format

### Request Body (JSON Data):
- `POST /predict` - Required: rows array
- `POST /advanced/filter-predictions` - Optional: filter criteria

---

## 💡 Tips for Using Swagger UI

1. **"No parameters" = Good!**
   - Just click "Execute"
   - No input needed

2. **Path Parameters:**
   - Enter value in the text box
   - Usually an ID or name

3. **Query Parameters:**
   - Fill in the fields shown
   - Required fields are marked with *
   - Optional fields can be left default

4. **Request Body:**
   - Click in the text area
   - Paste or type JSON
   - Use the example as a template

5. **Try It Out:**
   - Click "Try it out" button first
   - Then fill parameters
   - Then click "Execute"

---

## 🧪 Examples in Swagger UI

### Example 1: Health Check (No Parameters)
1. Find `GET /health`
2. Click "Try it out"
3. See "No parameters" ✅ (This is correct!)
4. Click "Execute"
5. ✅ Get health status

### Example 2: Equipment History (Path Parameter)
1. Find `GET /equipment/{equipment_id}/history`
2. Click "Try it out"
3. See `equipment_id` field
4. Enter: `PRESS-12`
5. Click "Execute"
6. ✅ Get history

### Example 3: Search (Query Parameter)
1. Find `GET /advanced/search`
2. Click "Try it out"
3. See `query` field (required)
4. Enter: `PRESS`
5. Optionally set `limit`: `10`
6. Click "Execute"
7. ✅ Get search results

### Example 4: Predict (Request Body)
1. Find `POST /predict`
2. Click "Try it out"
3. See request body box
4. Paste JSON with equipment data
5. Click "Execute"
6. ✅ Get predictions

---

## ✅ Summary

**"No parameters" is PERFECT for `/health`!**

- ✅ It means the endpoint doesn't need input
- ✅ Just click "Execute" to test it
- ✅ This is how health checks work
- ✅ Other endpoints may need parameters

**Different endpoints need different inputs:**
- Some need nothing (like `/health`)
- Some need an ID in the URL
- Some need query parameters
- Some need JSON data in the body

---

**🎉 Your `/health` endpoint is working correctly with "No parameters"!**

