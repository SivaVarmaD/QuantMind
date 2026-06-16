#!/usr/bin/env bash

set -euo pipefail

echo "======================================"
echo "Starting QuantMind Application"
echo "======================================"

wait_for_postgres() {

    if [[ -z "${DATABASE_URL:-}" ]]; then
        echo "DATABASE_URL not set. Skipping PostgreSQL readiness check."
        return
    fi

    echo "Waiting for PostgreSQL..."

    python <<'PYTHON'
import os
import sys
import time

from sqlalchemy import create_engine
from sqlalchemy import text


database_url = os.environ.get(
    "DATABASE_URL",
)

engine = create_engine(
    database_url,
)

max_attempts = 30

for attempt in range(
    1,
    max_attempts + 1,
):

    try:

        with engine.connect() as connection:

            connection.execute(
                text("SELECT 1"),
            )

        print(
            "PostgreSQL is ready.",
        )

        sys.exit(0)

    except Exception as exc:

        print(
            f"Attempt {attempt}/{max_attempts}: "
            f"PostgreSQL unavailable: {exc}",
        )

        time.sleep(2)

print(
    "Unable to connect to PostgreSQL.",
)

sys.exit(1)
PYTHON
}

wait_for_redis() {

    if [[ -z "${REDIS_HOST:-}" ]]; then
        echo "REDIS_HOST not set. Skipping Redis readiness check."
        return
    fi

    echo "Waiting for Redis..."

    python <<'PYTHON'
import os
import sys
import time

import redis


host = os.environ.get(
    "REDIS_HOST",
    "localhost",
)

port = int(
    os.environ.get(
        "REDIS_PORT",
        "6379",
    )
)

max_attempts = 30

for attempt in range(
    1,
    max_attempts + 1,
):

    try:

        client = redis.Redis(
            host=host,
            port=port,
        )

        client.ping()

        print(
            "Redis is ready.",
        )

        sys.exit(0)

    except Exception as exc:

        print(
            f"Attempt {attempt}/{max_attempts}: "
            f"Redis unavailable: {exc}",
        )

        time.sleep(2)

print(
    "Unable to connect to Redis.",
)

sys.exit(1)
PYTHON
}

run_migrations() {

    if [[ "${RUN_MIGRATIONS:-false}" != "true" ]]; then

        echo "Skipping migrations."

        return
    fi

    echo "Running database migrations..."

    if command -v alembic >/dev/null 2>&1; then

        alembic upgrade head

        echo "Migrations completed."

    else

        echo "Alembic not found. Skipping migrations."
    fi
}

initialize_application() {

    echo "Environment: ${ENVIRONMENT:-development}"

    echo "Application initialization completed."
}

wait_for_postgres

wait_for_redis

run_migrations

initialize_application

echo "Launching application:"
echo "$@"

exec "$@"
