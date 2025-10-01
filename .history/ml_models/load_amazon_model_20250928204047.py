import joblib
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load saved model + vectorizer + category map
model = joblib.load(os.path.join(BASE_DIR, "ml_models/amazon_random_category_model.pkl"))
vectorizer = joblib.load(os.path.join(BASE_DIR, "ml_models/amazon_random_vectorizer.pkl"))
CATEGORY_MAP = joblib.load(os.path.join(BASE_DIR, "ml_models/category_map.pkl"))

def predict_amazon_category(text: str) -> str:
    """Predicts simplified category for a given pitch text."""
    text_tfidf = vectorizer.transform([text])
    raw_category = model.predict(text_tfidf)[0]
    return CATEGORY_MAP.get(raw_category, raw_category)  # fallback if not mapped
