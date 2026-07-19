from pathlib import Path
import joblib

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Model paths
MODEL_PATH = BASE_DIR / "models" / "random_forest_fraud_model.pkl"
SCALER_PATH = BASE_DIR / "models" / "robust_scaler.pkl"

# Load model and scaler
model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)


def predict_transaction(transaction_df):
    """
    Predict whether a transaction is Fraud or Genuine.
    """

    scaled_data = scaler.transform(transaction_df)

    prediction = model.predict(scaled_data)

    probability = model.predict_proba(scaled_data)

    return prediction, probability