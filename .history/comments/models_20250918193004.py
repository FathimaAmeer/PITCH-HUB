from django.db import models

# Create your models here.
from django.conf import settings
from pitches.models import Pitch  # reuse your existing Pitch model

class Comment(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    pitch = models.ForeignKey(Pitch, on_delete=models.CASCADE, related_name='comments')
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    # ML moderation fields
    is_toxic = models.BooleanField(default=False)
    toxicity_score = models.FloatField(null=True, blank=True)
    flagged = models.BooleanField(default=False)

    def __str__(self):
        return f"Comment by {self.user} on {self.pitch}"
