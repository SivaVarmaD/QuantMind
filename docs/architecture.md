# Architecture

QuantMind is designed as a modular, service-oriented platform that separates analytical workflows, persistence concerns, execution simulation, and operational tooling into clearly defined layers.

---

## Architectural Goals

The platform was designed with the following objectives:

- Maintain clear separation of responsibilities.
- Support independent evolution of analytical components.
- Enable observability across critical workflows.
- Facilitate testing at multiple levels.
- Simplify deployment into containerized environments.
- Provide traceability for generated recommendations.

---

## High-Level Architecture

```text
┌─────────────────────────────────────────────┐
│                  Frontend                   │
│  React • Redux • React Query • Recharts    │
└─────────────────────┬───────────────────────┘
                      │
                      │ HTTPS
                      │
┌─────────────────────▼───────────────────────┐
│                 FastAPI API                 │
│ Authentication • Validation • Rate Limits  │
└─────────────────────┬───────────────────────┘
                      │
                      │
┌─────────────────────▼───────────────────────┐
│            Multi-Agent Orchestrator         │
└──────────────┬─────────────┬────────────────┘
               │             │
               │             │
       ┌───────▼───────┐ ┌───▼────────────┐
       │ Recommendation│ │ Backtesting    │
       │ Engine        │ │ Engine         │
       └───────────────┘ └────────────────┘
               │
               │
       ┌───────▼────────┐
       │ Execution      │
       │ Simulator      │
       └───────┬────────┘
               │
               │
┌──────────────▼──────────────────────────────┐
│ Persistence Layer                           │
│ PostgreSQL • Redis • FAISS                 │
└─────────────────────────────────────────────┘
```

---

## Frontend Layer

The frontend provides the primary interaction surface for users.

Responsibilities include:

- Dashboard presentation
- Recommendation generation workflows
- Backtesting interfaces
- Execution simulation interfaces
- Workflow trace inspection
- Authentication state management

### Technologies

- React
- TypeScript
- Redux Toolkit
- React Query
- Recharts
- Vite

---

## API Layer

The FastAPI layer exposes QuantMind functionality through RESTful interfaces.

Responsibilities include:

- Authentication
- Authorization
- Input validation
- Request routing
- Error handling
- Metrics exposure

### Major Endpoint Groups

| Endpoint Group | Responsibility |
|----------------|----------------|
| `/auth` | Authentication |
| `/recommendations` | Recommendation workflows |
| `/backtests` | Historical simulations |
| `/execution` | Portfolio simulation |
| `/traces` | Workflow inspection |
| `/health` | Operational visibility |

---

## Multi-Agent Orchestration

The orchestrator coordinates analytical components to produce recommendations.

General workflow:

1. Receive recommendation request.
2. Initialize workflow context.
3. Execute analytical agents.
4. Aggregate outputs.
5. Calculate confidence.
6. Generate rationale.
7. Persist results.
8. Record execution traces.

---

## Persistence Strategy

QuantMind employs multiple storage technologies optimized for distinct use cases.

### PostgreSQL

Used for:

- Recommendations
- Backtest records
- Portfolio snapshots
- Workflow traces

### Redis

Used for:

- Short-term caching
- Session acceleration
- Frequently requested artifacts

### FAISS

Used for:

- Vector similarity workloads
- Embedding retrieval scenarios

---

## Execution Simulator

The execution subsystem provides portfolio experimentation capabilities.

Supported functionality:

- Order submission
- Position updates
- Portfolio valuation
- Execution tracking
- Historical inspection

---

## Observability Stack

Operational visibility is provided through several integrated systems.

### Metrics

Collected using Prometheus-compatible instrumentation.

Examples include:

- Request throughput
- Latency distributions
- Agent execution counts
- Workflow activity

### Dashboards

Grafana dashboards visualize operational behavior.

Examples include:

- API performance
- Recommendation throughput
- Agent latency
- Infrastructure health

### Structured Logging

Logs provide machine-readable diagnostic information.

Examples include:

- Request identifiers
- Workflow identifiers
- Execution outcomes
- Exception traces

---

## Deployment Model

QuantMind targets Kubernetes-based environments.

Deployment characteristics:

- Containerized workloads
- Rolling updates
- Resource constraints
- Readiness probes
- Liveness probes
- Ingress-based routing

---

## Testing Strategy

Validation occurs at multiple layers.

| Layer | Purpose |
|---------|----------|
| Unit Tests | Component correctness |
| Frontend Tests | User interface validation |
| End-to-End Tests | Workflow verification |
| Performance Tests | Scalability validation |
| Security Scans | Risk identification |

---

## Architectural Principles

QuantMind follows several guiding principles:

- Explicit boundaries between layers
- Operational transparency
- Incremental extensibility
- Testability by design
- Strong typing across interfaces
- Infrastructure reproducibility

These principles support long-term maintainability and production readiness.
