# Runbook Gallery Makefile

.PHONY: help dev build test lint docker-up docker-down clean

help:
	@echo "Available targets:"
	@echo "  dev          - Start development environment"
	@echo "  build        - Build Docker image"
	@echo "  test         - Run tests"
	@echo "  lint         - Run linters"
	@echo "  docker-up    - Start Docker containers"
	@echo "  docker-down  - Stop Docker containers"
	@echo "  clean        - Clean up temporary files"

dev:
	@echo "Starting development environment..."
	@docker-compose up -d

build:
	@echo "Building Docker image..."
	@docker build -t runbook-gallery:latest .

test:
	@echo "Running tests..."
	@pytest

lint:
	@echo "Running linters..."
	@flake8 .
	@black --check .

docker-up:
	@echo "Starting Docker containers..."
	@docker-compose up -d

docker-down:
	@echo "Stopping Docker containers..."
	@docker-compose down

clean:
	@echo "Cleaning up..."
	@rm -rf dist/ build/ *.egg-info/
	@find . -type d -name "__pycache__" -exec rm -rf {} +
	@find . -type f -name "*.pyc" -delete
