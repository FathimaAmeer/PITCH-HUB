# pitches/ml_scoring.py
import joblib
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

# Load trained model + vectorizer
model = joblib.load("data/pitch_scoring_model.pkl")
vectorizer = joblib.load("data/tfidf_vectorizer.pkl")

def predict_score(description, likes_count, comments):
    """
    Predict AI score for a pitch based on text + numeric features
    """
    # Handle missing values
    description = description if description else ""

    # Convert description into vector
    text_features = vectorizer.transform([description]).toarray()

    # Add numeric features (likes + comments)
    numeric_features = np.array([[likes_count, comments]])

    # Combine
    features = np.hstack([text_features, numeric_features])

    # Predict
    score = model.predict(features)[0]
    return round(score, 2)
