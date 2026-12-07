.PHONY: run
VENV=.venv
PYTHON=$(VENV)\Scripts\python.exe
FLASK=$(PYTHON) -m flask --app "src.app:create_app(load_models=False)"

run:
	$(PYTHON) -m run

up:
	docker compose up -d

down:
	docker compose down
	
build:
	docker compose build

init: migrate-init migrate

migrate: migrate-create migrate-up

migrate-init:
	docker compose run --rm migrate db init

migrate-create:
	docker compose run --rm migrate db migrate -m "$(or $(MSG),auto migration)"

migrate-up:
	docker compose run --rm migrate db upgrade