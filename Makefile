.PHONY: setup run clean help

# Default target when you just run 'make'
help:
	@echo "Available commands:"
	@echo "  make setup   - Create virtual environment and install dependencies"
	@echo "  make run     - Run the CLI chat application"
	@echo "  make clean   - Remove virtual environment and Python cache files"

# 1. Setup the environment
setup:
	@echo "Creating virtual environment..."
	python3 -m venv venv
	@echo "Installing dependencies from requirements.txt..."
	./venv/bin/pip install -r requirements.txt
	@echo "Setup complete! Run 'make run' to start the application."

# 2. Run the application
run:
	@if [ ! -d "venv" ]; then \
		echo "Error: Virtual environment 'venv' not found. Please run 'make setup' first."; \
		exit 1; \
	fi
	@echo "Starting Multi-LLM Modular Engine..."
	./venv/bin/python -m src.main

# 3. Clean up environment and cache
clean:
	@echo "Cleaning up..."
	rm -rf venv
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	@echo "Clean up complete."