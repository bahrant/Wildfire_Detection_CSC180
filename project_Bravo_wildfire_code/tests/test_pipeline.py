"""Basic tests for the wildfire risk ML pipeline."""

import unittest

from src.config import DEFAULT_DATA_PATH
from src.data_loader import load_wildfire_data, split_features_and_target
from src.model import build_model


class TestWildfirePipeline(unittest.TestCase):
    def test_data_loads(self):
        data = load_wildfire_data(DEFAULT_DATA_PATH)
        self.assertGreater(len(data), 0)

    def test_model_can_fit_and_predict(self):
        data = load_wildfire_data(DEFAULT_DATA_PATH)
        X, y = split_features_and_target(data)
        model = build_model(random_state=42)
        model.fit(X, y)
        prediction = model.predict(X.head(1))
        self.assertIn(prediction[0], [0, 1, 2])


if __name__ == "__main__":
    unittest.main()
