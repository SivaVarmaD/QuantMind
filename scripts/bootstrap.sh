#!/usr/bin/env bash

set -euo pipefail

echo "======================================="
echo "QuantMind Development Bootstrap"
echo "======================================="

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

cd "${PROJECT_ROOT}/backend"

echo "[1/7] Checking Python..."

if ! command -v python3 >/dev/null 2>&1; then
    echo "Python 3 is required."
    exit 1
fi

echo "[2/7] Creating virtual environment..."

if [[ ! -d ".venv" ]]; then
    python3 -m venv .venv
fi

source .venv/bin/activate

echo "[3/7] Upgrading pip..."

python -m pip install --upgrade pip

echo "[4/7] Installing dependencies..."

pip install -r requirements.txt

if [[ -f requirements-dev.txt ]]; then
    pip install -r requirements-dev.txt
fi

echo "[5/7] Creating .env file..."

if [[ ! -f ".env" ]]; then
    cat > .env <<EOF
ENVIRONMENT=development
DATABASE_URL=postgresql://quantmind:quantmind@localhost:5432/quantmind
REDIS_HOST=localhost
REDIS_PORT=6379
JWT_SECRET_KEY=change-me
EOF
fi

echo "[6/7] Running database migrations..."

if command -v alembic >/dev/null 2>&1; then
    alembic upgrade head || true
fi

echo "[7/7] Bootstrap completed."

echo
echo "Activate environment:"
echo "source backend/.venv/bin/activate"
echo
echo "Run API:"
echo "uvicorn quantmind.api.app:app --reload"
