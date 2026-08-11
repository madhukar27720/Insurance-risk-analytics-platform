from fastapi import APIRouter
from app.db import get_connection, init_db
from app.model import predict
from app.schemas import RiskRequest, RiskResponse, PolicyCreate

router = APIRouter(prefix="/api/v1", tags=["Insurance"])

init_db()

@router.post("/risk/predict", response_model=RiskResponse)
def predict_risk(request: RiskRequest):
    score, level, recommendation = predict([
        request.age,
        request.annual_income,
        request.vehicle_age,
        request.claims_last_3_years,
        request.coverage_amount,
    ])
    return {
        "risk_score": score,
        "risk_level": level,
        "recommendation": recommendation,
    }

@router.post("/policies")
def create_policy(request: PolicyCreate):
    score, level, _ = predict([
        request.age,
        request.annual_income,
        request.vehicle_age,
        request.claims_last_3_years,
        request.coverage_amount,
    ])

    conn = get_connection()
    cur = conn.execute(
        """INSERT INTO policies
        (age, annual_income, vehicle_age, claims_last_3_years,
         coverage_amount, risk_score, risk_level)
        VALUES (?, ?, ?, ?, ?, ?, ?)""",
        (
            request.age, request.annual_income, request.vehicle_age,
            request.claims_last_3_years, request.coverage_amount,
            score, level
        ),
    )
    conn.commit()
    policy_id = cur.lastrowid
    conn.close()

    return {"policy_id": policy_id, "risk_score": score, "risk_level": level}

@router.get("/policies")
def list_policies():
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM policies ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return [dict(row) for row in rows]

@router.get("/analytics/summary")
def analytics_summary():
    conn = get_connection()
    row = conn.execute(
        """SELECT
            COUNT(*) AS total_policies,
            ROUND(AVG(risk_score), 2) AS average_risk_score,
            SUM(CASE WHEN risk_level = 'High' THEN 1 ELSE 0 END) AS high_risk,
            SUM(CASE WHEN risk_level = 'Medium' THEN 1 ELSE 0 END) AS medium_risk,
            SUM(CASE WHEN risk_level = 'Low' THEN 1 ELSE 0 END) AS low_risk
        FROM policies"""
    ).fetchone()
    conn.close()
    return dict(row)
