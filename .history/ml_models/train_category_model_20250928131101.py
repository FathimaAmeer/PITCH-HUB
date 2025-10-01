import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report

# Correct path
DATA_PATH = "./ml_data/ecommerceDataset.csv"

# Load full dataset (but we'll sample from it)
df = pd.read_csv(DATA_PATH)

# The dataset format is: Category, Description
df.columns = ["Category", "Description"]

# Drop missing rows
df = df.dropna()

# Randomly sample 5000 rows (ensures multiple categories)
df = df.sample(n=5000, random_state=42)

# Show available categories
print("🔎 Unique Categories in dataset:", df["Category"].unique())

# Features and labels
X = df["Description"]
y = df["Category"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# TF-IDF Vectorization
vectorizer = TfidfVectorizer(stop_words="english", max_features=5000)
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

# Train Logistic Regression model
model = LogisticRegression(max_iter=200)
model.fit(X_train_tfidf, y_train)

# Evaluate
y_pred = model.predict(X_test_tfidf)
print("\n📊 Classification Report:\n", classification_report(y_test, y_pred))

# Save model and vectorizer
joblib.dump(model, "ml_models/category_model.pkl")
joblib.dump(vectorizer, "ml_models/tfidf_vectorizer.pkl")

print("✅ Model and vectorizer saved successfully in ml_models/")
