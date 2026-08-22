from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor


def train_models(X_train, y_train):

    print("=" * 70)
    print("TRAINING MODELS")
    print("=" * 70)

    models = {

        "XGBoost": XGBRegressor(

            objective="reg:squarederror",

            n_estimators=300,

            learning_rate=0.05,

            max_depth=8,

            subsample=0.8,

            colsample_bytree=0.8,

            random_state=42,

            n_jobs=-1,
        ),
    }

    trained_models = {}

    for name, model in models.items():

        print(f"\nTraining {name}...")

        model.fit(X_train, y_train)

        trained_models[name] = model

        print("✓ Done")

    return trained_models