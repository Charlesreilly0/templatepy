.PHONY: sync test test-unit test-integration lint format typecheck check rename unbootstrap clean

sync: ## Install/update dependencies
	uv sync

test: ## Run the full test suite
	uv run pytest

test-unit: ## Run unit tests only
	uv run pytest tests/unit

test-integration: ## Run integration tests only
	uv run pytest tests/integration

lint: ## Lint the codebase
	uv run ruff check .

format: ## Format the codebase
	uv run ruff format .

typecheck: ## Run static type checking
	uv run ty check

check: lint typecheck test ## Run lint, typecheck, and tests

rename: ## Rename the project, usage: make rename name=my_new_project
	uv run python .bootstrap/rename_project.py $(name)

unbootstrap: ## Remove the .bootstrap folder once no longer needed
	rm -rf .bootstrap

clean: ## Remove caches and build artifacts
	rm -rf .pytest_cache .ruff_cache .mypy_cache dist build
	find . -type d -name __pycache__ -exec rm -rf {} +
