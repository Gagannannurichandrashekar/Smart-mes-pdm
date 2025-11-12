# 🚀 Quick Start Guide - Enhanced Smart MES PDM

## 1. Start the Server

```bash
uvicorn api.app:app --reload --port 8000
```

## 2. Open the Dashboard

**Open in your browser:**
```
http://127.0.0.1:8000/dashboard
```

You'll see:
- Real-time analytics
- Risk distribution charts
- Equipment statistics
- Recent predictions

## 3. Test the API

### Make a Prediction:
```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d @tests/sample_payload.json
```

### View Analytics:
```bash
curl http://127.0.0.1:8000/analytics
```

### Check Model Info:
```bash
curl http://127.0.0.1:8000/model/info
```

## 4. Explore All Features

- **Dashboard:** http://127.0.0.1:8000/dashboard
- **API Docs:** http://127.0.0.1:8000/docs
- **Analytics:** http://127.0.0.1:8000/analytics
- **Health:** http://127.0.0.1:8000/health

## 5. Run Test Script

```bash
bash test_enhancements.sh
```

---

**🎉 Your enhanced predictive maintenance system is ready!**
