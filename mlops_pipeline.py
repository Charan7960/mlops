"""
MLOps Pipeline — Hyperparameter Tuning with MLflow Tracking
Dataset : Iris (sklearn)
Model   : RandomForestClassifier
Tuning  : GridSearchCV + RandomizedSearchCV
"""

import warnings, os
warnings.filterwarnings("ignore")

import matplotlib
matplotlib.use("Agg")  # Non-interactive backend (saves to file without blocking)
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import (
    train_test_split, GridSearchCV, RandomizedSearchCV
)
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, confusion_matrix,
    ConfusionMatrixDisplay, classification_report
)
import mlflow
import mlflow.sklearn

# ─── Configuration ──────────────────────────────────────────────────────────
EXPERIMENT_NAME = "iris-hyperparameter-tuning"
RANDOM_STATE = 42
TEST_SIZE = 0.2
CV_FOLDS = 5
RESULTS_DIR = "results"
os.makedirs(RESULTS_DIR, exist_ok=True)

# ─── Data Loading & Splitting ───────────────────────────────────────────────
def load_data():
    iris = load_iris()
    X_train, X_test, y_train, y_test = train_test_split(
        iris.data, iris.target, test_size=TEST_SIZE,
        random_state=RANDOM_STATE, stratify=iris.target
    )
    print(f"✅ Data loaded — Train: {X_train.shape[0]}, Test: {X_test.shape[0]}")
    return X_train, X_test, y_train, y_test, iris.target_names

# ─── MLflow Logging Helper ──────────────────────────────────────────────────
def log_run(run_name, model, params, X_test, y_test, search_type):
    """Evaluate model, log everything to MLflow, return metrics dict."""
    y_pred = model.predict(X_test)
    metrics = {
        "accuracy":  accuracy_score(y_test, y_pred),
        "precision": precision_score(y_test, y_pred, average="weighted"),
        "recall":    recall_score(y_test, y_pred, average="weighted"),
    }

    with mlflow.start_run(run_name=run_name):
        mlflow.set_tag("search_type", search_type)
        mlflow.log_params(params)
        mlflow.log_metrics(metrics)
        mlflow.sklearn.log_model(model, artifact_path="model")

    print(f"  📊 {run_name} → Acc={metrics['accuracy']:.4f}  "
          f"Prec={metrics['precision']:.4f}  Rec={metrics['recall']:.4f}")
    return {**metrics, "params": params, "model": model,
            "search_type": search_type, "run_name": run_name}

# ─── Hyperparameter Tuning ──────────────────────────────────────────────────
def run_grid_search(X_train, y_train, X_test, y_test):
    print("\n🔍 Running Grid Search...")
    param_grid = {
        "n_estimators": [50, 100, 200],
        "max_depth":    [3, 5, 10, None],
        "min_samples_split": [2, 5],
    }
    gs = GridSearchCV(
        RandomForestClassifier(random_state=RANDOM_STATE),
        param_grid, cv=CV_FOLDS, scoring="accuracy", n_jobs=-1
    )
    gs.fit(X_train, y_train)

    # Log every combination tried
    results = []
    for i, params in enumerate(gs.cv_results_["params"]):
        rf = RandomForestClassifier(**params, random_state=RANDOM_STATE)
        rf.fit(X_train, y_train)
        r = log_run(f"grid_{i+1}", rf, params, X_test, y_test, "grid")
        results.append(r)

    return results, gs.best_params_

def run_random_search(X_train, y_train, X_test, y_test):
    print("\n🎲 Running Random Search...")
    param_dist = {
        "n_estimators": [25, 50, 100, 150, 200, 300],
        "max_depth":    [3, 5, 7, 10, 15, None],
        "min_samples_split": [2, 3, 5, 7, 10],
        "min_samples_leaf":  [1, 2, 4],
        "max_features":      ["sqrt", "log2", None],
    }
    rs = RandomizedSearchCV(
        RandomForestClassifier(random_state=RANDOM_STATE),
        param_dist, n_iter=15, cv=CV_FOLDS,
        scoring="accuracy", random_state=RANDOM_STATE, n_jobs=-1
    )
    rs.fit(X_train, y_train)

    results = []
    for i, params in enumerate(rs.cv_results_["params"]):
        rf = RandomForestClassifier(**params, random_state=RANDOM_STATE)
        rf.fit(X_train, y_train)
        r = log_run(f"random_{i+1}", rf, params, X_test, y_test, "random")
        results.append(r)

    return results, rs.best_params_

# ─── Visualization ──────────────────────────────────────────────────────────
def plot_results(all_results, best, target_names):
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))

    # --- 1. Metric comparison bar chart ---
    df = pd.DataFrame([{
        "run": r["run_name"], "accuracy": r["accuracy"],
        "precision": r["precision"], "recall": r["recall"],
        "type": r["search_type"]
    } for r in all_results])

    colors = {"grid": "#4A90D9", "random": "#E57373"}
    bar_colors = [colors[t] for t in df["type"]]

    axes[0].barh(df["run"], df["accuracy"], color=bar_colors, edgecolor="white")
    axes[0].set_xlabel("Accuracy")
    axes[0].set_title("Accuracy — All Runs")
    axes[0].axvline(best["accuracy"], color="#2E7D32", ls="--", lw=2, label="Best")
    axes[0].legend()

    # --- 2. Metric comparison for best model ---
    metric_names = ["accuracy", "precision", "recall"]
    metric_vals  = [best[m] for m in metric_names]
    bars = axes[1].bar(metric_names, metric_vals,
                       color=["#66BB6A", "#42A5F5", "#FFA726"], edgecolor="white")
    for bar, v in zip(bars, metric_vals):
        axes[1].text(bar.get_x() + bar.get_width()/2, v + 0.005,
                     f"{v:.4f}", ha="center", fontweight="bold")
    axes[1].set_ylim(0, 1.1)
    axes[1].set_title("Best Model — Metrics")

    # --- 3. Confusion matrix ---
    y_pred = best["model"].predict(X_test)
    cm = confusion_matrix(y_test, y_pred)
    ConfusionMatrixDisplay(cm, display_labels=target_names).plot(
        ax=axes[2], cmap="Blues", colorbar=False
    )
    axes[2].set_title("Best Model — Confusion Matrix")

    plt.tight_layout()
    path = os.path.join(RESULTS_DIR, "results.png")
    plt.savefig(path, dpi=150)
    plt.show()
    print(f"\n📈 Plot saved → {path}")

    # Log the plot as an artifact on the best run
    with mlflow.start_run(run_name="best_model_summary"):
        mlflow.log_artifact(path)
        mlflow.log_params(best["params"])
        mlflow.log_metrics({
            "best_accuracy": best["accuracy"],
            "best_precision": best["precision"],
            "best_recall": best["recall"],
        })
        mlflow.sklearn.log_model(best["model"], artifact_path="best_model")

# ─── Main Pipeline ──────────────────────────────────────────────────────────
if __name__ == "__main__":
    # Setup MLflow
    mlflow.set_tracking_uri("mlruns")
    mlflow.set_experiment(EXPERIMENT_NAME)

    # Load data
    X_train, X_test, y_train, y_test, target_names = load_data()

    # Run both search strategies
    grid_results,   grid_best_params   = run_grid_search(X_train, y_train, X_test, y_test)
    random_results, random_best_params = run_random_search(X_train, y_train, X_test, y_test)

    # Combine and find overall best
    all_results = grid_results + random_results
    best = max(all_results, key=lambda r: r["accuracy"])

    # Summary
    print("\n" + "=" * 60)
    print("🏆  BEST MODEL")
    print("=" * 60)
    print(f"  Search Type : {best['search_type'].upper()}")
    print(f"  Run Name    : {best['run_name']}")
    print(f"  Accuracy    : {best['accuracy']:.4f}")
    print(f"  Precision   : {best['precision']:.4f}")
    print(f"  Recall      : {best['recall']:.4f}")
    print(f"  Parameters  : {best['params']}")
    print("=" * 60)

    # Classification report for best model
    y_pred = best["model"].predict(X_test)
    print(f"\n📝 Classification Report:\n")
    print(classification_report(y_test, y_pred, target_names=target_names))

    # Visualize
    plot_results(all_results, best, target_names)

    print("\n✅ Pipeline complete! Run the MLflow UI with:")
    print("   mlflow ui --backend-store-uri mlruns")
    print("   Then open http://127.0.0.1:5000")
