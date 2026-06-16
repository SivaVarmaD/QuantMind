install:
	pip install -e backend

test:
	pytest backend/tests -v

lint:
	ruff check backend

format:
	black backend

run:
	uvicorn quantmind.api.main:app --reload
