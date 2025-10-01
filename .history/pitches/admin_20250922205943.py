from django.contrib import admin
from .models import Pitch, Profile, Comment


@admin.register(Pitch)
class PitchAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'user',
        'created_at',
        'likes_count',
        'ai_score',
        'human_score',
    )
    list_editable = ('human_score',)  # edit human_score directly in list view
    search_fields = ('title', 'description', 'user__username')
    list_filter = ('created_at',)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'pitch',
        'user',
        'is_toxic',
        'toxicity_score',
        'created_at',
    )
    list_filter = ('is_toxic', 'created_at')
    search_fields = ('content', 'user__username', 'pitch__title')


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'bio')
