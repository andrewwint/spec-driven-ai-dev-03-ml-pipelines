.PHONY: help test lint features train evaluate clean all synthetic verify

help:
	@echo "Course 3: ML Pipelines - Available targets:"
	@echo ""
	@echo "  make help       - Show this help"
	@echo "  make test       - Run all tests"
	@echo "  make lint       - Run linting"
	@echo "  make features   - Build feature pipeline"
	@echo "  make train      - Train models"
	@echo "  make evaluate   - Evaluate models"
	@echo "  make synthetic  - Generate synthetic data"
	@echo "  make clean      - Remove generated files"
	@echo "  make verify     - Verify setup"
	@echo ""
	@echo "Options:"
	@echo "  MODEL=path      - Model file (default: models/model.pkl)"
	@echo "  EXPERIMENT=path - Experiment proposal"

# Testing
test:
	pytest tests/ -v

test-features:
	pytest tests/test_features.py -v

test-evaluation:
	pytest tests/test_evaluation.py -v

# Linting
lint:
	ruff check src/ tests/

format:
	ruff format src/ tests/

# Pipeline
features:
	python src/features/build_features.py

MODEL ?= models/model.pkl
EXPERIMENT ?= experiments/001-seasonal-sales-regression.md

train:
	python src/models/train.py --experiment $(EXPERIMENT) --output $(MODEL)

evaluate:
	python src/evaluation/evaluate.py --model $(MODEL) --experiment $(EXPERIMENT)

# Synthetic data
synthetic:
	python -c "from src.data.synthetic import generate_all_datasets; generate_all_datasets()"

# Full pipeline
all: features train evaluate

# Cleanup
clean:
	rm -rf models/*.pkl data/processed/* data/features/* __pycache__ .pytest_cache

# Verify setup
verify:
	@python --version
	@python -c "import sklearn, pandas, numpy, joblib; print('All imports OK')"

# Pre-commit
install-hooks:
	pre-commit install
