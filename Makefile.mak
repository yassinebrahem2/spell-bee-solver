.PHONY: help setup install clean run test lint format screenshot

# Variables
PYTHON := python
VENV := venv
BIN := $(VENV)/bin
PYTHON_VENV := $(BIN)/python
PIP := $(BIN)/pip
PLAYWRIGHT := $(BIN)/playwright

# Default target
help:
	@echo "Spell Bee Solver - Available commands:"
	@echo ""
	@echo "  make setup       - Complete setup (venv + dependencies + browsers)"
	@echo "  make install     - Install Python dependencies only"
	@echo "  make run         - Run the spell bee solver"
	@echo "  make clean       - Remove generated files and caches"
	@echo "  make clean-all   - Remove everything including venv and wordlists"
	@echo "  make screenshot  - Open screenshots directory"
	@echo "  make wordlists   - Show downloaded word lists"
	@echo "  make update      - Update dependencies"
	@echo ""

# Complete setup
setup: venv install playwright
	@echo "✓ Setup complete! Run 'make run' to start the solver."

# Create virtual environment
venv:
	@echo "Creating virtual environment..."
	$(PYTHON) -m venv $(VENV)
	@echo "✓ Virtual environment created"

# Install Python dependencies
install: venv
	@echo "Installing Python dependencies..."
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt
	@echo "✓ Dependencies installed"

# Install Playwright browsers
playwright:
	@echo "Installing Playwright browsers..."
	$(PLAYWRIGHT) install chromium
	@echo "✓ Playwright chromium installed"

# Run the solver
run:
	@echo "Starting Spell Bee Solver..."
	$(PYTHON_VENV) main.py

# Update dependencies
update:
	@echo "Updating dependencies..."
	$(PIP) install --upgrade -r requirements.txt
	@echo "✓ Dependencies updated"

# Clean generated files
clean:
	@echo "Cleaning generated files..."
	rm -rf __pycache__
	rm -rf src/__pycache__
	rm -rf src/spell_bee_solver/__pycache__
	rm -f screenshots/*.png
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type d -name "__pycache__" -exec rm -rf {} +
	@echo "✓ Cleaned generated files"

# Clean everything including venv and wordlists
clean-all: clean
	@echo "Removing virtual environment and word lists..."
	rm -rf $(VENV)
	rm -rf wordlists/*.txt
	@echo "✓ Cleaned everything"

# Show wordlists
wordlists:
	@echo "Downloaded word lists:"
	@ls -lh wordlists/*.txt 2>/dev/null || echo "No word lists downloaded yet"

# Open screenshots directory
screenshot:
	@echo "Opening screenshots directory..."
	@if [ -d "screenshots" ]; then \
		if command -v xdg-open > /dev/null; then \
			xdg-open screenshots; \
		elif command -v open > /dev/null; then \
			open screenshots; \
		elif command -v explorer > /dev/null; then \
			explorer screenshots; \
		else \
			echo "Screenshots directory: ./screenshots"; \
		fi \
	else \
		echo "No screenshots directory found"; \
	fi
