# Deployment Guide - Smart MES PDM API
## Academic Project - Free Tier Deployment Options

This guide provides step-by-step instructions for deploying the Smart MES PDM API to free hosting platforms suitable for academic projects.

---

## 🚀 Quick Deploy Options

### Option 1: Render.com (Recommended - Easiest)
**Free Tier:** 750 hours/month, perfect for academic projects

#### Steps:
1. **Sign up** at [render.com](https://render.com) (free tier available)
2. **Connect your GitHub repository**
   - Click "New" → "Web Service"
   - Connect your GitHub account
   - Select the `smart-mes-pdm` repository
3. **Configure deployment:**
   - **Name:** `smart-mes-pdm-api`
   - **Environment:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn api.app:app --host 0.0.0.0 --port $PORT`
   - **Plan:** Free
4. **Deploy:**
   - Render will automatically detect `render.yaml` if present
   - Or use the manual configuration above
   - Click "Create Web Service"
5. **Your API will be available at:** `https://smart-mes-pdm-api.onrender.com`

#### Environment Variables (if needed):
- `PORT`: Automatically set by Render
- No other environment variables required for basic deployment

---

### Option 2: Railway.app
**Free Tier:** $5 credit/month, perfect for small projects

#### Steps:
1. **Sign up** at [railway.app](https://railway.app) (free tier available)
2. **Create a new project:**
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your repository
3. **Configure:**
   - Railway will auto-detect `railway.json`
   - Or it will auto-detect Python and Docker
4. **Deploy:**
   - Railway automatically builds and deploys
   - Your API will be available at: `https://your-app.up.railway.app`

---

### Option 3: Fly.io
**Free Tier:** 3 shared VMs, 160GB outbound data

#### Steps:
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
   - Follow the prompts
   - Fly.io will detect `fly.toml` configuration
   - Your API will be available at: `https://smart-mes-pdm.fly.dev`

---

### Option 4: AWS Lambda (Free Tier)
**Free Tier:** 1M requests/month, 400,000 GB-seconds

#### Prerequisites:
- AWS Account (free tier available)
- AWS CLI configured
- Docker installed

#### Steps:
1. **Build Docker image:**
   ```bash
   docker build -f docker/Dockerfile.lambda -t smart-mes-pdm-lambda .
   ```

2. **Create ECR repository:**
   ```bash
   aws ecr create-repository --repository-name smart-mes-pdm
   ```

3. **Push to ECR:**
   ```bash
   aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin <account-id>.dkr.ecr.us-east-1.amazonaws.com
   docker tag smart-mes-pdm-lambda:latest <account-id>.dkr.ecr.us-east-1.amazonaws.com/smart-mes-pdm:latest
   docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/smart-mes-pdm:latest
   ```

4. **Create Lambda function:**
   - Go to AWS Lambda Console
   - Create function → Container image
   - Select the ECR image
   - Configure API Gateway trigger

---

## 🧪 Testing Your Deployment

### Health Check:
```bash
curl https://your-app-url.com/health
```

### Prediction Endpoint:
```bash
curl -X POST https://your-app-url.com/predict \
  -H "Content-Type: application/json" \
  -d @tests/sample_payload.json
```

---

## 📋 Pre-Deployment Checklist

- [ ] Model files are committed (`models/latest/model.bin`, `models/latest/schema.json`)
- [ ] All dependencies are in `requirements.txt`
- [ ] `Dockerfile` is present (for Docker-based deployments)
- [ ] Health check endpoint works (`/health`)
- [ ] Test locally: `uvicorn api.app:app --host 0.0.0.0 --port 8000`

---

## 🔧 Troubleshooting

### Model Not Found Error:
- Ensure `models/latest/model.bin` and `models/latest/schema.json` are committed to git
- Check that model files are not in `.gitignore`

### Port Issues:
- Most platforms set `PORT` environment variable automatically
- Update start command to use `$PORT` or `0.0.0.0`

### Dependency Issues:
- Ensure all dependencies in `requirements.txt` are compatible
- Check Python version (3.9+ recommended)

---

## 📝 Academic Project Notes

This project is designed for academic purposes:
- **Project Name:** Smart MES Dashboard — Predictive Maintenance
- **Industry:** Automotive
- **ML Pipeline:** Pandas/Polars → LightGBM → MLflow → FastAPI → Docker → AWS Lambda
- **CI/CD:** GitHub Actions

All deployment configurations are set up for free tiers suitable for academic use.

---

## 🔗 Useful Links

- [Render.com Documentation](https://render.com/docs)
- [Railway.app Documentation](https://docs.railway.app)
- [Fly.io Documentation](https://fly.io/docs)
- [AWS Lambda Documentation](https://docs.aws.amazon.com/lambda)

---

## 💡 Tips for Academic Deployment

1. **Use Render.com** for the easiest deployment experience
2. **Monitor usage** to stay within free tier limits
3. **Keep model files small** - compress if necessary
4. **Use environment variables** for sensitive data
5. **Enable auto-deploy** from GitHub for easy updates

---

**Happy Deploying! 🚀**

