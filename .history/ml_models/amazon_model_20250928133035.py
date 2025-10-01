import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
import joblib

# Path to your Amazon dataset
DATA_PATH = "./ml_data/amazon_sample.csv"

# Load dataset
df = pd.read_csv(DATA_PATH, nrows=20000)

# Features = title, Labels = category_name
X = df['title'].astype(str)
y = df['category_name'].astype(str)

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# TF-IDF Vectorizer
vectorizer = TfidfVectorizer(stop_words="english", max_features=5000)
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

# Logistic Regression Model
model = LogisticRegression(max_iter=200, solver="lbfgs", multi_class="auto")
model.fit(X_train_tfidf, y_train)

# Predictions
y_pred = model.predict(X_test_tfidf)

# Report
print("\n📊 Classification Report:\n")
print(classification_report(y_test, y_pred))

# Save model and vectorizer
joblib.dump(model, "ml_models/amazon_category_model.pkl")
joblib.dump(vectorizer, "ml_models/amazon_vectorizer.pkl")

print("\n✅ Amazon category model and vectorizer saved in ml_models/")
