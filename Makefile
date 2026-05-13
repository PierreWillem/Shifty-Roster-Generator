run:
	uvicorn app.main:app --reload

test:
	pytest -q

lint:
	ruff check . || true

migrate:
	alembic upgrade head
