"""
Complete ML Pipeline
"""

from pathlib import Path
import pandas as pd

from src.ml_pipeline.feature_selector import prepare_features
from src.ml_pipeline.data_split import split_data
from src.ml_pipeline.model_trainer import train_models
from src.ml_pipeline.evaluator import evaluate_models
from src.ml_pipeline.model_saver import save_model


DATA = Path("data/processed/final_ml_dataset.parquet")


def run_pipeline():

    print("=" * 70)
    print("MACHINE LEARNING PIPELINE")
    print("=" * 70)

    df = pd.read_parquet(DATA)

    X, y, encoders = prepare_features(df)

    X_train, X_test, y_train, y_test = split_data(X, y)

    models = train_models(X_train, y_train)

    results = evaluate_models(
    models,
    X_test,
    y_test
    )

    print(results)

    results = evaluate_models(
        models,
        X_test,
        y_test,
    )

    best_model = models["XGBoost"]

    metrics = results.loc[
        results["Model"] == "XGBoost"
    ].iloc[0].to_dict()

    save_model(
        model=best_model,
        encoders=encoders,
        feature_columns=X_train.columns,
        metrics=metrics
    )
    print("\nChecking for Target Leakage")

    print(
        "target_next_month_rainfall" in X.columns
    )

    print(
        "target_rainfall_category" in X.columns
    )

    importance = pd.DataFrame({
    "Feature": X_train.columns,
    "Importance": models["XGBoost"].feature_importances_
    }).sort_values("Importance", ascending=False)

    print(importance.head(20))
    return models, results




if __name__ == "__main__":

    run_pipeline()