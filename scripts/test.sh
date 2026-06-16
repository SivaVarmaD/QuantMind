#!/usr/bin/env bash

set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

cd "${PROJECT_ROOT}/backend"

echo "Running QuantMind test suite..."

pytest \
    tests \
    -v \
    --cov=quantmind \
    --cov-report=term-missing \
    --cov-report=xml

echo "All tests completed successfully."
