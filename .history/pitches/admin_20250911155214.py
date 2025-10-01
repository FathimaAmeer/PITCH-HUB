# pitches/admin.py
from django.contrib import admin
from .models import Pitch, Profile

@admin.register(Pitch)
class PitchAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'created_at', 'likes_count')
    search_fields = ('title', 'description', 'user__username')

admin.site.register(Profile)
