# Smart MES Dashboard — Predictive Maintenance (Automotive)

**Academic Project** - Full ML Lifecycle Implementation

This is an end-to-end ML project I built for predictive maintenance:
- Data processing: Pandas/Polars
- Training: LightGBM (with MLflow) or scikit-learn fallback
- API: FastAPI
- Containerization: Docker
- Deployment: AWS Lambda (container) + Free options (Render, Railway, Fly.io)
- CI/CD: GitHub Actions

## 🚀 Quickstart

### Local Development
1. Setup: `python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt -e .`
2. Add data: Put your data at `data/raw/telemetry.csv` (sample included)
3. Train model:
   - Full LightGBM: `make train`
   - Fallback sklearn (works anywhere): `make train-sklearn`
4. Run server: `uvicorn api.app:app --reload --port 8000`
   - Test with: POST `/predict` using `tests/sample_payload.json`

### Free Deployment (Academic Use)
I've set this up for free deployment on multiple platforms:
- **Render.com** (easiest option) - config in `render.yaml`
- **Railway.app** - config in `railway.json`
- **Fly.io** - config in `fly.toml`
- **AWS Lambda** - see `docker/Dockerfile.lambda`

📖 More details: [DEPLOYMENT.md](DEPLOYMENT.md)

## 🌐 API Endpoints

### Core Endpoints
- `GET /` - API information
- `GET /health` - Health check with model status
- `POST /predict` - Get failure predictions with risk levels and recommendations
- `GET /dashboard` - **NEW!** Web dashboard for real-time monitoring

### Analytics & Insights
- `GET /analytics` - **NEW!** System analytics and statistics
- `GET /model/info` - **NEW!** Model information and performance metrics
- `GET /equipment/{equipment_id}/history` - **NEW!** Equipment prediction history

### Data Export
- `GET /export/predictions` - **NEW!** Export prediction history (CSV/JSON)

### Documentation
- `GET /docs` - Interactive API documentation (Swagger UI)
- `GET /redoc` - Alternative API documentation

## 📦 Project Structure

```
smart-mes-pdm/
├── api/                 # FastAPI application
├── src/                 # ML pipeline code
├── models/latest/       # Trained model files
├── data/                # Data files
├── docker/              # Docker configurations
├── .github/workflows/   # CI/CD pipelines
└── tests/               # Test files
```

## 🎯 Features

### ML Pipeline
- ✅ Predictive maintenance model for automotive industry
- ✅ Feature engineering with rolling statistics
- ✅ Model training with cross-validation
- ✅ LightGBM and scikit-learn support

### API & Services
- ✅ RESTful API with FastAPI
- ✅ **Real-time web dashboard** with interactive charts
- ✅ **Analytics and insights** endpoint
- ✅ **Equipment history tracking**
- ✅ **Risk level classification** with recommendations
- ✅ **Data export** capabilities (CSV/JSON)

### Infrastructure
- ✅ Docker containerization
- ✅ CI/CD with GitHub Actions
- ✅ Free tier deployment options
- ✅ Health checks and error handling
- ✅ Automatic prediction history storage

## 📚 Academic Use

This project demonstrates:
- Complete ML pipeline from data ingestion to deployment
- Model training and evaluation
- API development and containerization
- **Real-time analytics and visualization**
- **Historical data tracking and trend analysis**
- **Risk-based maintenance recommendations**
- Cloud deployment and CI/CD
- Best practices for production ML systems

## 🆕 Recent Enhancements

See [ENHANCEMENTS_COMPLETE.md](ENHANCEMENTS_COMPLETE.md) for full details:

- ✅ **Web Dashboard** - Real-time monitoring with interactive charts
- ✅ **Analytics Endpoint** - Comprehensive system statistics
- ✅ **Risk Classification** - Automatic risk levels with recommendations
- ✅ **Equipment History** - Track equipment health over time
- ✅ **Data Export** - Generate CSV/JSON reports
- ✅ **Model Info** - Performance metrics and version tracking

## 🔧 Requirements

- Python 3.9+
- See `requirements.txt` for dependencies

## 📝 License

Academic project - Free for educational use.
