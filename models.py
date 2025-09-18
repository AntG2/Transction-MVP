from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class Transaction(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    amount: float
    merchant: str
    mcc: str  # Merchant Category Code
    ts: datetime = Field(index=True)
    lat: float
    lon: float
    device_id: str = Field(index=True)
    is_fraud: Optional[bool] = Field(default=None)  # For training labels


class ScoreRequest(BaseModel):
    user_id: str
    amount: float
    merchant: str
    mcc: str
    lat: float
    lon: float
    device_id: str


class RuleHit(BaseModel):
    rule_name: str
    value: float
    threshold: float
    description: str


class ScoreResponse(BaseModel):
    risk_score: float
    rule_hits: list[RuleHit]
    reasons: list[str]
    action: str  # "approve", "review", "decline"