#!/usr/bin/env bash

set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

cd "${PROJECT_ROOT}/backend"

echo "Running formatting checks..."

black --check .

echo "Running import sorting checks..."

isort --check-only .

echo "Running linting..."

flake8 .

echo "Running type checks..."

mypy quantmind

echo "Lint checks passed."
