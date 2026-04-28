.DEFAULT_GOAL := help

.PHONY: install dev test build up down logs help

install: ## Installe les dépendances (première utilisation)
	uv sync --extra dev

dev: ## Lance l'API en local avec hot reload (port 8000)
	uv run uvicorn property.frameworks.fastapi.app:app --reload --host 0.0.0.0 --port 8000

test: ## Lance tous les tests avec couverture
	uv run pytest

build: ## Construit les images Docker
	docker compose build

up: ## Démarre tous les containers
	docker compose up -d

down: ## Arrête et supprime tous les containers
	docker compose down

logs: ## Affiche les logs de l'API en temps réel
	docker compose logs -f api

help: ## Affiche cette aide
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
		| awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-12s\033[0m %s\n", $$1, $$2}'
