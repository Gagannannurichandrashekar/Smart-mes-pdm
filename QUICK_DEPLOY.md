# 🚀 Quick Deployment Guide - Academic Project

## Step 1: Prepare Your Repository

1. **Ensure model files are committed:**
   ```bash
   git add models/latest/model.bin models/latest/schema.json
   git commit -m "Add model files for deployment"
   ```

2. **Push to GitHub:**
   ```bash
   git push origin main
   ```

## Step 2: Choose Your Platform (Recommended: Render.com)

### 🌟 Option A: Render.com (Easiest - 5 minutes)

1. **Sign up:** Go to [render.com](https://render.com) and sign up (free)

2. **Create New Web Service:**
   - Click "New" → "Web Service"
   - Connect your GitHub account
   - Select `smart-mes-pdm` repository

3. **Configure:**
   - **Name:** `smart-mes-pdm-api` (or any name)
   - **Environment:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn api.app:app --host 0.0.0.0 --port $PORT`
   - **Plan:** Free

4. **Deploy:**
   - Click "Create Web Service"
   - Wait 3-5 minutes for deployment
   - Your API will be live at: `https://smart-mes-pdm-api.onrender.com`

5. **Test:**
   ```bash
   curl https://smart-mes-pdm-api.onrender.com/health
   ```

---

### 🚂 Option B: Railway.app (5 minutes)

1. **Sign up:** Go to [railway.app](https://railway.app)

2. **Create Project:**
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your repository

3. **Deploy:**
   - Railway auto-detects the configuration
   - Your API will be live automatically

---

### 🪰 Option C: Fly.io (10 minutes)

1. **Install Fly CLI:**
   ```bash
   curl -L https://fly.io/install.sh | sh
   ```

2. **Sign up:**
   ```bash
   fly auth signup
   ```

3. **Deploy:**
   ```bash
   fly launch
   ```
   - Follow prompts
   - Your API will be live at: `https://smart-mes-pdm.fly.dev`

---

## Step 3: Test Your Deployment

### Health Check:
```bash
curl https://your-app-url.com/health
```

Expected response:
```json
{"status": "ok"}
```

### Prediction Test:
```bash
curl -X POST https://your-app-url.com/predict \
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

---

## 🎓 Academic Project Information

**Project:** Smart MES Dashboard — Predictive Maintenance (Automotive)

**Features:**
- ML Pipeline: Pandas/Polars → LightGBM → MLflow → FastAPI
- Docker containerization
- CI/CD with GitHub Actions
- Free tier deployment

**Use Case:** Academic project demonstrating full ML lifecycle from data to deployment

---

## 🐛 Troubleshooting

### Model Not Found
- Ensure `models/latest/model.bin` and `models/latest/schema.json` are in your repository
- Check that they're not in `.gitignore`

### Deployment Fails
- Check build logs in your platform's dashboard
- Ensure all dependencies are in `requirements.txt`
- Verify Python version (3.9+)

### API Not Responding
- Check if the service is running (may take 30-60 seconds to wake up on free tiers)
- Verify the health endpoint: `/health`
- Check platform logs for errors

---

## 📝 Next Steps

1. ✅ Deploy to your chosen platform
2. ✅ Test the API endpoints
3. ✅ Share your deployed API URL
4. ✅ Document your deployment process

---

**Need help?** Check the full [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions.

