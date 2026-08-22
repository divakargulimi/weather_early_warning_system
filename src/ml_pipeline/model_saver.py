"""
Save trained model and metadata.
"""

from pathlib import Path
import joblib
import json

MODEL_DIR = Path("models")


def save_model(model, encoders, feature_columns, metrics=None):

    MODEL_DIR.mkdir(exist_ok=True)

    # Save XGBoost model
    joblib.dump(
        model,
        MODEL_DIR / "xgboost_model.pkl"
    )

    # Save encoders
    joblib.dump(
        encoders,
        MODEL_DIR / "label_encoders.pkl"
    )

    # Save feature names
    joblib.dump(
        list(feature_columns),
        MODEL_DIR / "feature_columns.pkl"
    )

    # Save evaluation metrics (optional)
    if metrics is not None:
        with open(MODEL_DIR / "model_metrics.json", "w") as f:
            json.dump(metrics, f, indent=4)

    print("=" * 60)
    print("MODEL SAVED SUCCESSFULLY")
    print("=" * 60)

    print("Saved Files:")
    print("✓ xgboost_model.pkl")
    print("✓ label_encoders.pkl")
    print("✓ feature_columns.pkl")

    if metrics is not None:
        print("✓ model_metrics.json")