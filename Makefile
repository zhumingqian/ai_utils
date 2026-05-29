.PHONY: install run test lint docker-up docker-down

install:
	pip install -r requirements.txt

run:
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

test:
	pytest

lint:
	python -m compileall app

docker-up:
	docker-compose up -d --build

docker-down:
	docker-compose down
