# test_toxic.py
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import math

MODEL_NAME = "unitary/toxic-bert"   # change if you prefer another HF model
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
BATCH_SIZE = 8

print("Device:", DEVICE)
print("Loading model...")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME)
model.to(DEVICE)
model.eval()

labels = [model.config.id2label[i] for i in range(model.config.num_labels)]
print("Labels:", labels)

sigmoid = torch.nn.Sigmoid()

def predict_batch(texts):
    """
    texts: list[str]
    returns: list[dict(label->prob)]
    """
    enc = tokenizer(texts, padding=True, truncation=True, return_tensors="pt")
    enc = {k: v.to(DEVICE) for k, v in enc.items()}
    with torch.no_grad():
        out = model(**enc)
        logits = out.logits  # shape (batch_size, num_labels) or (batch_size, 1)
        # Heuristic: many toxic models are treated as multi-label -> use sigmoid
        if model.config.num_labels == 1:
            probs = sigmoid(logits).squeeze(-1)        # shape (batch,)
            probs = probs.unsqueeze(-1)               # make shape (batch, 1)
        else:
            # Use sigmoid to get independent probabilities for each label (multi-label).
            probs = sigmoid(logits)                   # shape (batch, num_labels)

    results = []
    for p in probs.cpu().tolist():
        results.append({labels[i]: float(p[i]) for i in range(len(labels))})
    return results

def classify_toxicity(text, threshold=0.5):
    """Return True if considered toxic (by 'toxic' label probability > threshold).
    Works even if label names differ (case-insensitive search)."""
    result = predict_batch([text])[0]
    # Find a label that looks like 'toxic' (case-insensitive)
    toxic_label = None
    for lab in result.keys():
        if "toxic" in lab.lower() or "toxicity" in lab.lower():
            toxic_label = lab
            break
    # Fallback: if not found, try 'severe_toxic' or use max label
    if toxic_label is None:
        for lab in result.keys():
            if "severe" in lab.lower():
                toxic_label = lab
                break
    if toxic_label is None:
        # fallback: pick label with highest prob
        toxic_label = max(result.keys(), key=lambda k: result[k])

    return result[toxic_label], result

# Sample usage
comments = [
    "I love your work, amazing job!",
    "You are such an idiot and a loser.",
    "I'm going to kill you",
    "This is terrible but you can improve.",
    "Get lost!"
]

# Batch inference
all_results = []
for i in range(0, len(comments), BATCH_SIZE):
    batch = comments[i:i+BATCH_SIZE]
    batch_res = predict_batch(batch)
    all_results.extend(batch_res)

for comment, res in zip(comments, all_results):
    # get a toxic score (robust)
    toxic_score, full = classify_toxicity(comment)
    print("\nComment:", comment)
    print("Per-label probs:", {k: round(v, 3) for k, v in res.items()})
    print("Chosen toxic score:", round(toxic_score, 3), "(>=0.5 => toxic)")

# Example: use classify_toxicity to make binary decision
for c in comments:
    score, _ = classify_toxicity(c)
    print(f"Comment: '{c[:30]:30}' -> {'TOXIC' if score > 0.5 else 'CLEAN'} (score={score:.3f})")
