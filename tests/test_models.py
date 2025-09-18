import pytest
from datetime import datetime
from models import Transaction, ScoreRequest, ScoreResponse, RuleHit


def test_transaction_model():
    transaction = Transaction(
        user_id="user123",
        amount=100.0,
        merchant="Test Store",
        mcc="5411",
        ts=datetime.now(),
        lat=40.7128,
        lon=-74.0060,
        device_id="device123"
    )
    assert transaction.user_id == "user123"
    assert transaction.amount == 100.0


def test_score_request_model():
    request = ScoreRequest(
        user_id="user123",
        amount=100.0,
        merchant="Test Store",
        mcc="5411",
        lat=40.7128,
        lon=-74.0060,
        device_id="device123"
    )
    assert request.user_id == "user123"
    assert request.amount == 100.0


def test_rule_hit_model():
    rule_hit = RuleHit(
        rule_name="velocity_check",
        value=5.0,
        threshold=3.0,
        description="Too many transactions in short time"
    )
    assert rule_hit.rule_name == "velocity_check"
    assert rule_hit.value == 5.0


def test_score_response_model():
    response = ScoreResponse(
        risk_score=0.8,
        rule_hits=[],
        reasons=["High velocity detected"],
        action="review"
    )
    assert response.risk_score == 0.8
    assert response.action == "review"