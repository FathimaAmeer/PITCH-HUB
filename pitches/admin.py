from django.contrib import admin
from .models import Pitch, Profile, Comment


# 🔹 Custom filter for top-level categories
class TopCategoryFilter(admin.SimpleListFilter):
    title = "Top Categories"        # label in the sidebar
    parameter_name = "top_category" # query param

    def lookups(self, request, model_admin):
        return [
            ("Books", "Books"),
            ("Food", "Food"),
            ("Clothing & Jewelry", "Clothing & Jewelry"),
            ("Electronics", "Electronics"),
            ("Household", "Household"),
            ("Sports", "Sports"),
            ("Beauty", "Beauty"),
            ("Pets", "Pets"),
            ("Baby", "Baby"),
            ("Automotive", "Automotive"),
            ("Music", "Music"),
            ("Arts & Crafts", "Arts & Crafts"),
        ]

    def queryset(self, request, queryset):
        if self.value():
            return queryset.filter(category__icontains=self.value())
        return queryset


@admin.register(Pitch)
class PitchAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'user',
        'category',      # 🔹 show predicted category
        'created_at',
        'likes_count',
        'ai_score',
        'human_score',
    )
    list_editable = ('human_score',)
    search_fields = ('title', 'description', 'user__username', 'category')
    list_filter = ('created_at', 'ai_score', TopCategoryFilter)  # 🔹 use custom filter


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
