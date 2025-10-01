# users/models.py

# No custom models for now.
# We are only using Django's built-in User model
# (username, email, password, etc.)
from django.db import models
from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver
from PIL import Image
import os


class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    bio = models.TextField(blank=True)
    profile_image = models.ImageField(
        upload_to="profile_pics/",
        default="profile_pics/default.png",
        blank=True,
    )
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} Profile"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        try:
            img_path = self.profile_image.path
            if os.path.exists(img_path):
                img = Image.open(img_path)
                max_size = (500, 500)
                if img.height > 500 or img.width > 500:
                    img.thumbnail(max_size)
                    img.save(img_path)
        except Exception:
            pass

    # ---------- Extra Stats ----------
    @property
    def total_pitches(self):
        return self.user.pitches.count()

    @property
    def total_likes_received(self):
        return sum(pitch.likes.count() for pitch in self.user.pitches.all())

    @property
    def total_comments(self):
        return self.user.comment_set.count()

    @property
    def average_ai_score(self):
        pitches = self.user.pitches.exclude(ai_score__isnull=True)
        if pitches.exists():
            return round(sum(p.ai_score for p in pitches) / pitches.count(), 2)
        return None


# Signals: create Profile when a User is created
@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
    else:
        try:
            instance.profile.save()
        except Exception:
            Profile.objects.get_or_create(user=instance)
