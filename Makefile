.PHONY: venv install train train-sklearn api mlflow docker-api test format

venv:
	python -m venv .venv && . .venv/bin/activate && pip install -U pip

install:
	pip install -e . -r requirements.txt

train:
	python -m src.train --input data/raw/telemetry.csv

train-sklearn:
	python -m src.train_sklearn --input data/raw/telemetry.csv

api:
	uvicorn api.app:app --reload --port 8000

mlflow:
	mlflow ui --backend-store-uri file:./models/mlruns --default-artifact-root ./models/mlruns --port 5000

docker-api:
	docker build -f docker/Dockerfile.api -t smart-mes-pdm:api .
	docker run --rm -p 8000:8000 -v $PWD/models/latest:/app/models/latest smart-mes-pdm:api

test:
	pytest -q
