import pandas as pd

# Path to your Amazon dataset (update if needed)
DATA_PATH = "./ml_data/amazon_sample.csv"

# Load the first 20,000 rows for testing
df = pd.read_csv(DATA_PATH, nrows=20000)

# 🔎 Print dataset structure
print("📑 Columns in dataset:", df.columns.tolist())
print("\n📝 First 5 rows:\n", df.head(5))

# Stop here for debugging
import sys
sys.exit("✅ Debug complete — check the columns above.")
