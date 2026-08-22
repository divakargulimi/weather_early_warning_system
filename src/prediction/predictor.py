"""
Uses the trained XGBoost model to predict rainfall.
"""

from src.prediction.model_loader import load_prediction_assets


class RainfallPredictor:

    def __init__(self):

        self.model, _, _ = load_prediction_assets()

    # ------------------------------------------

    def predict(self, features):
        """
        Predict rainfall for one feature vector.

        Parameters
        ----------
        features : pandas.DataFrame

        Returns
        -------
        float
        """

        prediction = self.model.predict(features)

        return float(prediction[0])

    # ------------------------------------------

    def predict_batch(self, features):

        return self.model.predict(features)