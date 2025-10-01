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
        upload_to='profile_pics/',
        default='profile_pics/default.png',
        blank=True
    )
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} Profile"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        # Resize large images to 500x500 max (optional)
        try:
            img_path = self.profile_image.path
            if os.path.exists(img_path):
                img = Image.open(img_path)
                max_size = (500, 500)
                if img.height > 500 or img.width > 500:
                    img.thumbnail(max_size)
                    img.save(img_path)
        except Exception:
            # ignore errors on save/resizing during development
            pass

# Signals: create Profile when a User is created
@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
    else:
        # save in case something changed
        try:
            instance.profile.save()
        except Exception:
            # profile might not exist yet if created before migration; create it
            Profile.objects.get_or_create(user=instance)
