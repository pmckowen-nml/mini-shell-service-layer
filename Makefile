IMAGE ?= mini-shell
UV = uv run --locked
.PHONY: help install run typecheck build test lint format coverage check docker-build docker-test docker-run

help:
	@printf '%s\n' 'make install | run | check | typecheck | build | test | lint | format | coverage' 'make docker-build | docker-test | docker-run'
install:
	uv sync --locked
run:
	@$(UV) mini-shell
typecheck:
	$(UV) mypy src
build:
	uv build
test:
	$(UV) pytest -q
lint:
	$(UV) ruff check src tests
	$(UV) ruff format --check src tests
format:
	$(UV) ruff format src tests
coverage:
	$(UV) pytest -q --cov=mini_shell --cov-report=term-missing
check: typecheck build test lint
docker-build:
	docker build -t $(IMAGE) .
docker-test:
	docker build --target test -t $(IMAGE)-test .
	docker run --rm $(IMAGE)-test
docker-run: docker-build
	docker run --rm -it $(IMAGE)
