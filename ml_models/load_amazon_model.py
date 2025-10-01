# ml_models/load_amazon_model.py
import joblib
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(BASE_DIR, "amazon_random_category_model.pkl")
VECTORIZER_PATH = os.path.join(BASE_DIR, "amazon_random_vectorizer.pkl")
CATEGORY_MAP_PATH = os.path.join(BASE_DIR, "category_map.pkl")

# load (these will raise if files are missing)
model = joblib.load(MODEL_PATH)
vectorizer = joblib.load(VECTORIZER_PATH)
CATEGORY_MAP = joblib.load(CATEGORY_MAP_PATH)

def predict_amazon_category(text: str) -> str:
    """Return simplified category for given text (title+description)."""
    text = (text or "").strip()
    if not text:
        return "Uncategorized"
    vec = vectorizer.transform([text])
    raw = model.predict(vec)[0]
    return CATEGORY_MAP.get(raw, raw)
