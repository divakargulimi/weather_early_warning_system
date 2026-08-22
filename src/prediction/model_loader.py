"""
Loads the trained model and all required artifacts.
"""

from pathlib import Path
import joblib


MODEL_DIR = Path("models")


def load_prediction_assets():

    print("=" * 60)
    print("LOADING PREDICTION ASSETS")
    print("=" * 60)

    model = joblib.load(
        MODEL_DIR / "xgboost_model.pkl"
    )

    encoders = joblib.load(
        MODEL_DIR / "label_encoders.pkl"
    )

    feature_columns = joblib.load(
        MODEL_DIR / "feature_columns.pkl"
    )

    print("✓ Model Loaded")
    print("✓ Encoders Loaded")
    print("✓ Feature Columns Loaded")

    return model, encoders, feature_columns


if __name__ == "__main__":

    model, encoders, features = load_prediction_assets()

    print(type(model))
    print(len(features))