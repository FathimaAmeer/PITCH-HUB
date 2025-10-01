import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
import joblib

# Path to random sample
DATA_PATH = "./ml_data/amazon_sample_random.csv"

# Load dataset
df = pd.read_csv(DATA_PATH)

# Features and labels
X = df['title'].astype(str)
y = df['category_name'].astype(str)

# Show categories before mapping
print("🔎 Raw categories (first 20):", y.unique()[:20])
print("Total raw categories:", y.nunique())

# ✅ Simplify categories
CATEGORY_MAP = {
    "Clothing, Shoes  Jewelry": "Clothing & Jewelry",
    "Grocery  Gourmet Food": "Food",
    "Books": "Books",
    "Electronics": "Electronics",
    "Home  Kitchen": "Household",
    "Industrial  Scientific": "Industrial",
    "Automotive Tires  Wheels": "Automotive",
    "Motorcycle Accessories  Parts": "Motorcycle",
    "Toys  Games": "Toys",
    "Beauty  Personal Care": "Beauty",
    "Garden  Outdoor": "Plants",
    # fallback handled later
}

# Apply mapping (fallback = keep original if not mapped)
y = y.apply(lambda c: CATEGORY_MAP.get(c, c))

print("🔎 Simplified categories (first 20):", y.unique()[:20])
print("Total simplified categories:", y.nunique())

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# TF-IDF
vectorizer = TfidfVectorizer(stop_words="english", max_features=10000)
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

# Logistic Regression
model = LogisticRegression(max_iter=300)
model.fit(X_train_tfidf, y_train)

# Evaluate
y_pred = model.predict(X_test_tfidf)
print("\n📊 Classification Report:\n")
print(classification_report(y_test, y_pred))

# Save model + vectorizer + mapping
joblib.dump(model, "ml_models/amazon_random_category_model.pkl")
joblib.dump(vectorizer, "ml_models/amazon_random_vectorizer.pkl")
joblib.dump(CATEGORY_MAP, "ml_models/category_map.pkl")

print("\n✅ Amazon random-sample model, vectorizer, and category map saved in ml_models/")
