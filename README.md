# Transaction Intelligence MVP

A fraud detection system that scores credit card transactions in real-time using a hybrid rules + machine learning approach.

## Features

- **Fast Scoring**: <150ms p95 latency for transaction scoring
- **Hybrid Model**: Combines rule-based checks with LightGBM classifier
- **Structured Explanations**: JSON-formatted reasons for scoring decisions
- **REST API**: FastAPI-based service with `/score` endpoint
- **Synthetic Data**: Built-in generator for testing and development

## Project Structure

```
.
├── main.py                 # FastAPI application with endpoints
├── models.py              # SQLModel schemas and Pydantic models
├── data_generator.py      # Synthetic transaction data generator
├── requirements.txt       # Python dependencies
├── tests/                 # Test suite
│   ├── test_main.py      # API endpoint tests
│   └── test_models.py    # Model validation tests
└── README.md             # This file
```

## Quick Start

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Generate Synthetic Data**
   ```bash
   python data_generator.py
   ```

3. **Start the API Server**
   ```bash
   python main.py
   ```

4. **Test the API**
   ```bash
   curl -X POST "http://localhost:8000/score" \
        -H "Content-Type: application/json" \
        -d '{
          "user_id": "user123",
          "amount": 1500.00,
          "merchant": "Electronics Store",
          "mcc": "5732",
          "lat": 40.7128,
          "lon": -74.0060,
          "device_id": "device123"
        }'
   ```

## API Endpoints

### Health Check
```
GET /health
```

### Score Transaction
```
POST /score
```

**Request Body:**
```json
{
  "user_id": "string",
  "amount": 0.0,
  "merchant": "string",
  "mcc": "string",
  "lat": 0.0,
  "lon": 0.0,
  "device_id": "string"
}
```

**Response:**
```json
{
  "risk_score": 0.0,
  "rule_hits": [
    {
      "rule_name": "string",
      "value": 0.0,
      "threshold": 0.0,
      "description": "string"
    }
  ],
  "reasons": ["string"],
  "action": "approve|review|decline"
}
```

## Development

### Running Tests
```bash
pytest
```

### Data Generation
The synthetic data generator creates realistic transaction patterns with configurable fraud rates:

- **Normal Patterns**: Users have consistent spending habits, preferred merchants, and home locations
- **Fraud Patterns**: High amounts, geographic anomalies, velocity spikes, device mismatches

### Next Steps (Implementation Roadmap)

1. **Feature Engineering**: Implement user-level rolling features (amount z-score, velocity, geo-distance)
2. **Rules Engine**: Add velocity, geographic, and device mismatch rules
3. **ML Model**: Train LightGBM classifier on synthetic data
4. **Explanations**: LLM-based structured explanation generation
5. **Performance**: Optimize for <150ms p95 latency
6. **Testing**: Comprehensive rule determinism and model drift tests

## Tech Stack

- **Framework**: FastAPI
- **Data**: Polars, SQLModel
- **ML**: LightGBM, scikit-learn
- **Testing**: pytest
- **Database**: PostgreSQL (SQLite for local development)

## Goals

- **Latency**: p95 <150ms on laptop
- **Accuracy**: AUC ≥0.75 on synthetic holdout
- **Reliability**: 100% JSON schema validation for explanations
- **Coverage**: ≥15 unit tests, all passing