# Load dataset
df = pd.read_csv(DATA_PATH)

# Features and labels
X = df['title'].astype(str)
y = df['category_name'].astype(str)

# Apply mapping (fallback = keep original if not mapped)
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
}
y = y.apply(lambda c: CATEGORY_MAP.get(c, c))

# ⚠️ Remove categories with too few samples
min_samples = 30
valid_cats = y.value_counts()[y.value_counts() >= min_samples].index
mask = y.isin(valid_cats)
X, y = X[mask], y[mask]

print("🔎 Categories after filtering:", len(valid_cats))
print("Sample categories:", valid_cats[:20])
