.PHONY: help build up down logs shell migrate makemigrations createsuperuser static clean test lint format

help:
	@echo "Available commands:"
	@echo "  make build              - Build Docker images"
	@echo "  make up                 - Start all services"
	@echo "  make down               - Stop all services"
	@echo "  make logs               - View logs from all services"
	@echo "  make logs-web           - View logs from web service"
	@echo "  make shell              - Access Django shell"
	@echo "  make migrate            - Run database migrations"
	@echo "  make makemigrations     - Create new migrations"
	@echo "  make createsuperuser    - Create admin user"
	@echo "  make static             - Collect static files"
	@echo "  make clean              - Remove containers and volumes"
	@echo "  make test               - Run tests"
	@echo "  make lint               - Run code linting"
	@echo "  make format             - Format code with black"

build:
	docker-compose build

up:
	docker-compose up -d

down:
	docker-compose down

logs:
	docker-compose logs -f

logs-web:
	docker-compose logs -f web

logs-db:
	docker-compose logs -f db

shell:
	docker-compose exec web python manage.py shell

bash:
	docker-compose exec web bash

migrate:
	docker-compose exec web python manage.py migrate

makemigrations:
	docker-compose exec web python manage.py makemigrations

createsuperuser:
	docker-compose exec web python manage.py createsuperuser

static:
	docker-compose exec web python manage.py collectstatic --noinput

clean:
	docker-compose down -v

test:
	docker-compose exec web python manage.py test

lint:
	docker-compose exec web flake8 . --exclude=migrations

format:
	docker-compose exec web black . --exclude=migrations

ps:
	docker-compose ps

restart:
	docker-compose restart

restart-web:
	docker-compose restart web

rebuild:
	docker-compose down
	docker-compose build
	docker-compose up -d

dbshell:
	docker-compose exec db psql -U postgres -d drf_crud_db
