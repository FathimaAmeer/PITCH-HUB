from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='pitch_profile')
    bio = models.TextField(blank=True)
    profile_image = models.ImageField(upload_to='profile_pics/', default='default.jpg')

    def __str__(self):
        return self.user.username


class Pitch(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='pitches')
    title = models.CharField(max_length=200)
    description = models.TextField()
    video = models.FileField(upload_to='pitch_videos/', blank=True, null=True)
    thumbnail = models.ImageField(upload_to='pitch_thumbnails/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    likes = models.ManyToManyField(User, related_name='liked_pitches', blank=True)

    # ---------- ML fields ----------
    ai_score = models.FloatField(null=True, blank=True, db_index=True,
                                 help_text="Predicted AI score (0-100). Populated by ML model.")
    human_score = models.FloatField(null=True, blank=True,
                                    help_text="Optional human-provided score (0-100) used as training label.")

    # --------------------------------

    def __str__(self):
        return self.title

    def likes_count(self):
        return self.likes.count()


class Comment(models.Model):
    pitch = models.ForeignKey(Pitch, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    # 🔹 toxicity fields (already present)
    is_toxic = models.BooleanField(default=False)
    toxicity_score = models.FloatField(null=True, blank=True)

    def __str__(self):
        return f"Comment by {self.user.username} on {self.pitch.title}"
