import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report

# Path to your Amazon sample
DATA_PATH = "./ml_data/amazon_sample.csv"

# Load dataset (limit to avoid memory overload)
df = pd.read_csv(DATA_PATH, nrows=20000)

# The dataset format is usually: Category, Title
df.columns = ["Category", "Description"]

# Drop missing rows
df = df.dropna()

# Show unique categories
print("🔎 Found categories:", df["Category"].unique()[:20])
print("Total categories:", df["Category"].nunique())

# Sample for balance
df = df.sample(n=10000, random_state=42)

X = df["Description"]
y = df["Category"]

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
print("\n📊 Classification Report:\n", classification_report(y_test, y_pred))

# Save model + vectorizer
joblib.dump(model, "ml_models/amazon_category_model.pkl")
joblib.dump(vectorizer, "ml_models/amazon_tfidf_vectorizer.pkl")

print("✅ Amazon model and vectorizer saved in ml_models/")
