# 🚀 MLOps — Hyperparameter Tuning with MLflow

A minimal MLOps pipeline demonstrating automated hyperparameter tuning and experiment tracking using Python, scikit-learn, and MLflow.

## Features

- **Dataset**: Iris (sklearn) — 150 samples, 3 classes
- **Model**: RandomForestClassifier
- **Tuning**: Grid Search (24 combos) + Random Search (15 combos)
- **Tracking**: MLflow logs parameters, metrics, and models for all 39 runs
- **Visualization**: Accuracy comparison, best model metrics, confusion matrix

## Quick Start

```bash
# Install dependencies
pip install scikit-learn mlflow matplotlib pandas

# Run the pipeline
python mlops_pipeline.py

# Launch MLflow UI
mlflow ui --backend-store-uri mlruns
# Open http://127.0.0.1:5000
```

## Results

| Metric    | Score  |
|-----------|--------|
| Accuracy  | 96.67% |
| Precision | 96.97% |
| Recall    | 96.67% |

## Project Structure

```
mlops/
├── mlops_pipeline.py          # Complete ML pipeline (single file)
├── create_ppt.py              # Generates project presentation
├── requirements.txt           # Python dependencies
├── step_by_step_guide.txt     # Detailed usage guide
├── MLOps_Hyperparameter_Tuning.pptx  # Project presentation
└── .gitignore
```

## Technologies

- **Python** — Core language
- **scikit-learn** — ML models, tuning, evaluation
- **MLflow** — Experiment tracking & model registry
- **Matplotlib** — Results visualization
