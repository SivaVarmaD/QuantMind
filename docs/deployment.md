# Deployment Guide

This document describes how to deploy QuantMind in local, containerized, and Kubernetes environments.

---

# Deployment Targets

QuantMind supports multiple deployment models:

| Environment | Purpose |
|-------------|----------|
| Local Development | Feature development |
| Docker Compose | Integrated testing |
| Kubernetes | Production workloads |

---

# Prerequisites

Recommended tooling:

| Tool | Minimum Version |
|-------|------------------|
| Python | 3.11 |
| Node.js | 20 |
| Docker | 25 |
| Kubernetes | 1.29 |
| Terraform | 1.7 |
| Helm | 3.15 |

---

# Local Development

## Backend Setup

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Apply migrations:

```bash
alembic upgrade head
```

Run the backend:

```bash
uvicorn quantmind.api.app:app --reload
```

---

## Frontend Setup

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

---

# Docker Deployment

Build backend image:

```bash
docker build \
    -f backend/docker/Dockerfile \
    -t quantmind-api \
    backend
```

Start supporting services:

```bash
docker compose up -d
```

Validate deployment:

```bash
curl http://localhost:8000/health
```

---

# Kubernetes Deployment

Apply namespace resources:

```bash
kubectl apply \
    -f backend/k8s/
```

Verify deployment:

```bash
kubectl get pods
```

Check services:

```bash
kubectl get services
```

Check ingress:

```bash
kubectl get ingress
```

---

# Configuration

Important environment variables:

| Variable | Description |
|-----------|-------------|
| DATABASE_URL | PostgreSQL connection |
| REDIS_HOST | Redis hostname |
| REDIS_PORT | Redis port |
| JWT_SECRET_KEY | Authentication secret |
| ENVIRONMENT | Deployment environment |

---

# Terraform Deployment

Initialize Terraform:

```bash
terraform init
```

Review infrastructure changes:

```bash
terraform plan
```

Apply infrastructure:

```bash
terraform apply
```

---

# CI/CD Pipeline

GitHub Actions automates:

- Testing
- Linting
- Container builds
- Security scans
- Kubernetes deployments

Workflow files:

```text
.github/workflows/
├── tests.yml
├── docker.yml
├── deploy.yml
└── security.yml
```

---

# Monitoring Setup

Prometheus configuration:

```text
monitoring/prometheus.yml
```

Grafana dashboards:

```text
monitoring/grafana/
```

Available visibility includes:

- API throughput
- Agent execution metrics
- Recommendation activity
- Infrastructure utilization

---

# Health Verification

Health endpoint:

```bash
curl http://localhost:8000/health
```

Metrics endpoint:

```bash
curl http://localhost:8000/metrics
```

Version endpoint:

```bash
curl http://localhost:8000/version
```

---

# Scaling Considerations

Recommended practices:

- Configure horizontal pod autoscaling.
- Use managed PostgreSQL services.
- Enable Redis persistence where appropriate.
- Isolate monitoring workloads.
- Define resource requests and limits.
- Establish backup procedures.

---

# Disaster Recovery

Suggested recovery practices:

- Backup PostgreSQL regularly.
- Preserve Kubernetes manifests.
- Store Terraform state securely.
- Retain container image history.
- Document restoration procedures.

---

# Production Checklist

Before production deployment, verify:

- [ ] All tests pass.
- [ ] Security scans complete successfully.
- [ ] Migrations have been reviewed.
- [ ] Resource limits are configured.
- [ ] Monitoring dashboards are operational.
- [ ] Alerting policies have been defined.
- [ ] Secrets are managed securely.
- [ ] Backup procedures are documented.

---

# Support Process

Recommended operational workflow:

1. Monitor dashboards.
2. Review alerts.
3. Inspect workflow traces.
4. Investigate logs.
5. Roll back deployments if necessary.
6. Perform root-cause analysis.
7. Document remediation actions.

QuantMind is designed to support iterative evolution while maintaining operational reliability through automation, observability, and strong deployment practices.
