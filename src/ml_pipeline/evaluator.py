import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)


def evaluate_models(models, X_test, y_test):

    results = []

    print("=" * 70)
    print("MODEL EVALUATION")
    print("=" * 70)

    for name, model in models.items():

        print(f"\nEvaluating {name}")

        pred = model.predict(X_test)

        mae = mean_absolute_error(y_test, pred)

        rmse = np.sqrt(mean_squared_error(y_test, pred))

        r2 = r2_score(y_test, pred)

        results.append({
            "Model": name,
            "MAE": mae,
            "RMSE": rmse,
            "R2": r2
        })

        print(f"MAE  : {mae:.4f}")
        print(f"RMSE : {rmse:.4f}")
        print(f"R2   : {r2:.4f}")

        # -----------------------------
        # Residual Statistics
        # -----------------------------

        residuals = y_test - pred

        print("\nResidual Statistics")

        print(residuals.describe())

        # -----------------------------
        # Prediction Plot
        # -----------------------------

        plt.figure(figsize=(7,7))

        plt.scatter(
            y_test,
            pred,
            alpha=0.3,
            s=5
        )

        plt.plot(
            [y_test.min(), y_test.max()],
            [y_test.min(), y_test.max()],
            "r--"
        )

        plt.xlabel("Actual")
        plt.ylabel("Predicted")
        plt.title(f"{name} Prediction")

        plt.show()

        # -----------------------------
        # Feature Importance
        # -----------------------------

        if hasattr(model, "feature_importances_"):

            importance = pd.DataFrame({

                "Feature": X_test.columns,

                "Importance": model.feature_importances_

            })

            importance = importance.sort_values(
                "Importance",
                ascending=False
            )

            print("\nTop 20 Features")

            print(importance.head(20))

    return pd.DataFrame(results)