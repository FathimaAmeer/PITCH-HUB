import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.utils import resample
import joblib

# Path to random sample
DATA_PATH = "./ml_data/amazon_sample_random.csv"

# Load dataset
df = pd.read_csv(DATA_PATH)

# -----------------------------
# Balance the dataset
# -----------------------------
# Split Sports vs others
df_majority = df[df['category_name'] == "Sports & Outdoors"]
df_minority = df[df['category_name'] != "Sports & Outdoors"]

# Downsample Sports (reduce from 13k → 2000)
df_majority_downsampled = resample(
    df_majority,
    replace=False,
    n_samples=2000,
    random_state=42
)

# Combine balanced dataset
df = pd.concat([df_majority_downsampled, df_minority])

print("✅ Balanced category counts:\n", df['category_name'].value_counts().head(20))

# Features and labels
X = df['title'].astype(str)
y = df['category_name'].astype(str)

# ✅ Simplify categories (mapping Amazon → clean names)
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
    "Sports & Outdoors": "Sports",
    "Pet Supplies": "Pets",
    "Office Products": "Office",
    "Baby Products": "Baby",
    "Health & Personal Care": "Health",
    "Musical Instruments": "Music",
    "Arts, Crafts & Sewing": "Arts & Crafts",
}
y = y.apply(lambda c: CATEGORY_MAP.get(c, c))

# ⚠️ Remove categories with too few samples
min_samples = 30
valid_cats = y.value_counts()[y.value_counts() >= min_samples].index
mask = y.isin(valid_cats)
X, y = X[mask], y[mask]

print("🔎 Categories after filtering:", len(valid_cats))
print("Sample categories:", valid_cats[:20].tolist())

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# TF-IDF
vectorizer = TfidfVectorizer(stop_words="english", max_features=10000)
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

# Logistic Regression (balanced!)
model = LogisticRegression(max_iter=300, class_weight="balanced")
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
