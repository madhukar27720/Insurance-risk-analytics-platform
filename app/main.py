from fastapi import FastAPI
from app.routes import router

app = FastAPI(
    title="Insurance Risk Analytics API",
    version="1.0.0",
    description="Portfolio project demonstrating REST APIs, ML risk scoring, SQL persistence and analytics."
)

app.include_router(router)

@app.get("/health", tags=["System"])
def health():
    return {"status": "healthy", "service": "insurance-risk-api"}
