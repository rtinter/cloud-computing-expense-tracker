
start:
	docker compose up --build

stop:
	docker compose down

test:
	docker compose run --rm --build tests
	docker compose rm --stop --force -v db-test

logs:
	docker compose logs -f api

reset-db:
	docker compose down -v
	docker compose up -d --build

lint:
	docker compose run --rm --build --no-deps tests ruff check .
