from pydantic import BaseModel, Field

class RiskRequest(BaseModel):
    age: int = Field(ge=18, le=90)
    annual_income: float = Field(gt=0)
    vehicle_age: int = Field(ge=0, le=40)
    claims_last_3_years: int = Field(ge=0, le=20)
    coverage_amount: float = Field(gt=0)

class RiskResponse(BaseModel):
    risk_score: float
    risk_level: str
    recommendation: str

class PolicyCreate(RiskRequest):
    pass
