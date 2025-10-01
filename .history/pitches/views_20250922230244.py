# -------------------------
# Leaderboard
# -------------------------
def leaderboard(request):
    qs = Pitch.objects.annotate(
        likes_count=Count('likes', distinct=True),
        comments_count=Count('comments', distinct=True),
    ).annotate(
        engagement_score=ExpressionWrapper(
            F('likes_count') * 2 + F('comments_count'),
            output_field=IntegerField()
        )
    ).order_by(
        F('ai_score').desc(nulls_last=True),   # 🔹 sort by AI score (ML model)
        F('human_score').desc(nulls_last=True), # 🔹 then by human labels (if any)
        '-engagement_score',                   # 🔹 then by engagement
        '-created_at'                          # 🔹 latest pitches win ties
    )

    paginator = Paginator(qs, 10)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    return render(request, 'pitches/leaderboard.html', {
        'page_obj': page_obj
    })
