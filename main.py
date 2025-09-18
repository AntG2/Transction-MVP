from fastapi import FastAPI
from contextlib import asynccontextmanager
import uvicorn
from models import ScoreRequest, ScoreResponse, RuleHit

app = FastAPI(title="Transaction Intelligence MVP", version="1.0.0")


@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "transaction-intelligence"}


@app.get("/")
async def root():
    return {"message": "Transaction Intelligence MVP API"}


@app.post("/score", response_model=ScoreResponse)
async def score_transaction(request: ScoreRequest):
    # TODO: Implement actual scoring logic
    return ScoreResponse(
        risk_score=0.1,
        rule_hits=[],
        reasons=["Low risk transaction"],
        action="approve"
    )


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)