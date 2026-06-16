# API Reference

QuantMind exposes a REST API for interacting with recommendation workflows, backtesting, execution simulation, tracing, and operational endpoints.

---

## Base URL

```text
https://api.quantmind.ai
```

For local development:

```text
http://localhost:8000
```

---

## Authentication

Protected endpoints require a bearer token.

Example header:

```http
Authorization: Bearer <access_token>
```

---

# Authentication Endpoints

## Login

```http
POST /auth/login
```

### Request

```json
{
    "username": "user@example.com",
    "password": "password"
}
```

### Response

```json
{
    "access_token": "<jwt>",
    "token_type": "bearer"
}
```

---

# Recommendation Endpoints

## Generate Recommendation

```http
POST /recommendations
```

### Request

```json
{
    "symbol": "AAPL"
}
```

### Response

```json
{
    "symbol": "AAPL",
    "recommendation": "BUY",
    "confidence": 0.91,
    "rationale": "Positive multi-agent consensus.",
    "component_scores": {
        "technical": 0.95,
        "sentiment": 0.87,
        "risk": 0.89
    }
}
```

---

## Retrieve Recommendation History

```http
GET /recommendations
```

### Query Parameters

| Parameter | Type | Required |
|-----------|--------|-----------|
| symbol | string | No |

---

## Retrieve Latest Recommendation

```http
GET /recommendations/{symbol}
```

---

# Backtesting Endpoints

## Execute Backtest

```http
POST /backtests
```

### Request

```json
{
    "symbol": "AAPL",
    "strategy_name": "quantmind_default",
    "initial_capital": 100000
}
```

### Response

```json
{
    "symbol": "AAPL",
    "strategy_name": "quantmind_default",
    "total_return": 0.18,
    "trades": 42,
    "metrics": {
        "sharpe_ratio": 1.42,
        "sortino_ratio": 1.68,
        "maximum_drawdown": 0.12,
        "win_rate": 0.58,
        "cagr": 0.15,
        "volatility": 0.21
    }
}
```

---

## Retrieve Backtest History

```http
GET /backtests
```

---

## Retrieve Specific Backtest

```http
GET /backtests/{id}
```

---

# Execution Endpoints

## Submit Order

```http
POST /execution/orders
```

### Request

```json
{
    "symbol": "AAPL",
    "side": "BUY",
    "order_type": "MARKET",
    "quantity": 25
}
```

### Response

```json
{
    "execution_id": "exec_123",
    "status": "FILLED"
}
```

---

## Retrieve Portfolio

```http
GET /execution/portfolio
```

---

## Retrieve Account Summary

```http
GET /execution/summary
```

---

## Retrieve Execution History

```http
GET /execution/history
```

---

# Trace Endpoints

## Retrieve Workflow List

```http
GET /traces
```

### Query Parameters

| Parameter | Description |
|-----------|-------------|
| symbol | Filter by symbol |
| request_id | Filter by request |

---

## Retrieve Workflow Details

```http
GET /traces/{workflow_id}
```

---

# Operational Endpoints

## Health Check

```http
GET /health
```

### Example Response

```json
{
    "status": "healthy",
    "components": {
        "database": {
            "status": "healthy"
        },
        "redis": {
            "status": "healthy"
        }
    }
}
```

---

## Metrics Endpoint

```http
GET /metrics
```

Prometheus-compatible metrics endpoint.

---

## Version Endpoint

```http
GET /version
```

Example response:

```json
{
    "application": "QuantMind",
    "version": "1.0.0",
    "environment": "production"
}
```

---

# HTTP Status Codes

| Status Code | Meaning |
|-------------|----------|
| 200 | Success |
| 201 | Resource created |
| 400 | Invalid request |
| 401 | Authentication required |
| 403 | Authorization failure |
| 404 | Resource not found |
| 422 | Validation error |
| 429 | Rate limit exceeded |
| 500 | Internal server error |

---

# Rate Limiting

Protected endpoints may be subject to request limits.

When limits are exceeded, the API returns:

```http
429 Too Many Requests
```

Clients should implement retry strategies with exponential backoff.

---

# Versioning Strategy

QuantMind currently exposes version 1 APIs.

Future breaking changes should be introduced through explicit API versioning.

Example:

```text
/v1/recommendations
/v2/recommendations
```
