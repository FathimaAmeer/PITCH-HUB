from celery import shared_task
from transformers import pipeline
from django.conf import settings

# Load Hugging Face toxicity model (first time it will download weights)
toxic_classifier = pipeline("text-classification", model=settings.TOXICITY_MODEL_NAME)

@shared_task
def classify_comment(comment_id, content):
    """
    Celery task to classify whether a comment is toxic or not.
    """
    from pitches.models import Comment  # local import to avoid circular issues

    try:
        result = toxic_classifier(content[:512])[0]  # take first 512 chars
        label = result['label']
        score = float(result['score'])

        is_toxic = (label.lower() == "toxic" and score >= settings.TOXICITY_THRESHOLD)

        # Update comment in DB
        comment = Comment.objects.get(id=comment_id)
        comment.is_toxic = is_toxic
        comment.toxicity_score = score
        comment.flagged = 1 if is_toxic else 0
        comment.save()

        return {"comment_id": comment_id, "is_toxic": is_toxic, "score": score}

    except Exception as e:
        return {"error": str(e)}
