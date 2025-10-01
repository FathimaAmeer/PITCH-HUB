import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

MODEL_NAME = "unitary/toxic-bert"
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

# Load once at import
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME)
model.to(DEVICE)
model.eval()

sigmoid = torch.nn.Sigmoid()
LABELS = [model.config.id2label[i] for i in range(model.config.num_labels)]

def predict_probs(texts, batch_size=8):
    results = []
    for i in range(0, len(texts), batch_size):
        batch = texts[i:i+batch_size]
        enc = tokenizer(batch, padding=True, truncation=True, return_tensors="pt")
        enc = {k: v.to(DEVICE) for k, v in enc.items()}
        with torch.no_grad():
            out = model(**enc)
            logits = out.logits
            if model.config.num_labels == 1:
                probs = sigmoid(logits).squeeze(-1).unsqueeze(-1)
            else:
                probs = sigmoid(logits)
        for p in probs.cpu().tolist():
            results.append({LABELS[i]: float(p[i]) for i in range(len(LABELS))})
    return results

def get_toxic_score(result_dict):
    # find a label containing "toxic"
    toxic_label = None
    for lab in result_dict.keys():
        if "toxic" in lab.lower():
            toxic_label = lab
            break
    if toxic_label is None:
        toxic_label = max(result_dict.keys(), key=lambda k: result_dict[k])
    return result_dict[toxic_label]

def classify_toxicity(text, threshold=0.5):
    probs = predict_probs([text])[0]
    score = get_toxic_score(probs)
    return (score > threshold, score, probs)
