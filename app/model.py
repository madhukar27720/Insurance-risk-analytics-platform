from pathlib import Path
import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

MODEL_PATH = Path("data/risk_model.joblib")

def build_model():
    rng = np.random.default_rng(42)
    n = 1500

    age = rng.integers(18, 80, n)
    income = rng.uniform(20000, 180000, n)
    vehicle_age = rng.integers(0, 20, n)
    claims = rng.integers(0, 6, n)
    coverage = rng.uniform(5000, 250000, n)

    risk_signal = (
        0.025 * (age - 35)
        + 0.55 * claims
        + 0.05 * vehicle_age
        + 0.000002 * coverage
        - 0.000004 * income
    )
    probability = 1 / (1 + np.exp(-risk_signal))
    y = (rng.random(n) < probability).astype(int)

    X = np.column_stack([age, income, vehicle_age, claims, coverage])

    model = Pipeline([
        ("scaler", StandardScaler()),
        ("classifier", RandomForestClassifier(
            n_estimators=150, random_state=42, class_weight="balanced"
        ))
    ])
    model.fit(X, y)
    joblib.dump(model, MODEL_PATH)
    return model

def get_model():
    if not MODEL_PATH.exists():
        return build_model()
    return joblib.load(MODEL_PATH)

def predict(features):
    model = get_model()
    X = np.array([features])
    probability = float(model.predict_proba(X)[0][1])
    score = round(probability * 100, 2)

    if score >= 70:
        level = "High"
        recommendation = "Review policy carefully and consider additional underwriting checks."
    elif score >= 40:
        level = "Medium"
        recommendation = "Standard underwriting review with additional risk validation."
    else:
        level = "Low"
        recommendation = "Suitable for standard underwriting workflow."

    return score, level, recommendation
