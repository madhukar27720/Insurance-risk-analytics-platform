# Insurance Risk Analytics Platform

A portfolio-ready insurance risk analytics application built with Python, FastAPI, SQLite, and scikit-learn.

## Features
- REST API for customer and policy risk assessment
- Input validation with Pydantic
- ML-based insurance risk prediction
- SQLite persistence
- Analytics endpoint
- Interactive Swagger documentation
- Docker support

## Run locally

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs

## Docker

```bash
docker build -t insurance-risk-api .
docker run -p 8000:8000 insurance-risk-api
```

## API endpoints

- `GET /health`
- `POST /api/v1/risk/predict`
- `POST /api/v1/policies`
- `GET /api/v1/policies`
- `GET /api/v1/analytics/summary`

> This is a portfolio/educational project. The model is not intended for real insurance underwriting decisions.
