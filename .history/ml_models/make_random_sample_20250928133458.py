import pandas as pd

# Full dataset (adjust path if needed)
DATA_PATH = "D:/titles_to_categories.csv"
OUTPUT_PATH = "./ml_data/amazon_sample_random.csv"

# Load dataset in chunks (so we don’t overload memory)
chunks = pd.read_csv(DATA_PATH, chunksize=200000)

sampled_chunks = []

for i, chunk in enumerate(chunks):
    print(f"Processing chunk {i+1}...")
    # Only keep category and title columns
    chunk = chunk[['title', 'category_name']].dropna()
    # Randomly sample 5000 rows from each chunk
    sampled_chunks.append(chunk.sample(n=5000, random_state=42))

# Combine into one DataFrame
df_sample = pd.concat(sampled_chunks)

# Shuffle and keep 100k rows
df_sample = df_sample.sample(n=100000, random_state=42)

# Save
df_sample.to_csv(OUTPUT_PATH, index=False)

print(f"✅ Saved random 100k sample to {OUTPUT_PATH}")
