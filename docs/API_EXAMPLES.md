# API examples

## Risk prediction

```bash
curl -X POST http://127.0.0.1:8000/api/v1/risk/predict ^
  -H "Content-Type: application/json" ^
  -d "{"age":30,"annual_income":75000,"vehicle_age":4,"claims_last_3_years":1,"coverage_amount":50000}"
```

## Create policy

POST `/api/v1/policies` with the same JSON body.

## Analytics

GET `/api/v1/analytics/summary`
