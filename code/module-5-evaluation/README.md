# ML Pipeline Project

> Course 3: ML Pipelines — From Exploration to Deployment

An ML pipeline that teaches spec-driven development with AI skills for model training and evaluation.

## Quick Start

```bash
pip install -r requirements.txt
python -m src.data.synthetic  # Generate sample data
make help
```

## Project Structure

```
ml-pipeline/
├── data/
│   ├── raw/          # Source data
│   ├── processed/    # Cleaned data
│   └── features/     # ML-ready features
├── experiments/      # Experiment proposals
├── models/           # Trained model artifacts
├── notebooks/        # Exploration notebooks
├── src/
│   ├── data/         # Data generation/loading
│   ├── features/     # Feature engineering
│   ├── models/       # Training and prediction
│   └── evaluation/   # Model evaluation
└── tests/            # Test suite
```
