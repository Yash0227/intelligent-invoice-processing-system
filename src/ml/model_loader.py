import joblib
from src.config import RISK_MODEL_PATH, PRIORITY_MODEL_PATH, FEATURE_COLUMNS_PATH

def load_models():
    risk_model = joblib.load(RISK_MODEL_PATH)
    priority_model = joblib.load(PRIORITY_MODEL_PATH)
    feature_columns = joblib.load(FEATURE_COLUMNS_PATH)

    return risk_model, priority_model, feature_columns
