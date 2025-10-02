from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Count, F, IntegerField, ExpressionWrapper
from django.contrib import messages

from .models import Pitch, Comment
from .forms import PitchForm, CommentForm
from .ml_toxic import classify_toxicity   # toxic comment classifier
from .ml_scoring import predict_score     # AI scoring function


# -------------------------
# Home Page
# -------------------------
def home(request):
    return render(request, 'home.html')


# -------------------------
# Create a Pitch
# -------------------------
@login_required
def create_pitch(request):
    if request.method == 'POST':
        form = PitchForm(request.POST, request.FILES)
        if form.is_valid():
            pitch = form.save(commit=False)
            pitch.user = request.user

            # 🔹 Generate AI score using ML model
            pitch.ai_score = predict_score(
                pitch.description,
                0,   # no likes yet
                0    # no comments yet
            )

            pitch.save()

            # ✅ Success notification
            messages.success(request, "✅ Your pitch has been uploaded successfully!")

            return redirect('pitch_list')
    else:
        form = PitchForm()
    return render(request, 'pitches/create_pitch.html', {'form': form})


# -------------------------
# List all Pitches (with Category Filter)
# -------------------------
def pitch_list(request):
    query = request.GET.get('q')  # selected category
    pitches = Pitch.objects.all().order_by('-created_at')

    if query:
        pitches = pitches.filter(category__iexact=query)  # filter exact category

    # get unique categories for dropdown
    categories = Pitch.objects.values_list('category', flat=True).distinct()

    return render(request, 'pitches/pitch_list.html', {
        'pitches': pitches,
        'query': query,
        'categories': categories,
    })


# -------------------------
# Like/Unlike a Pitch
# -------------------------
@login_required
def toggle_like(request, pk):
    if request.method != 'POST':
        return redirect('pitch_list')

    pitch = get_object_or_404(Pitch, pk=pk)
    user = request.user

    if user in pitch.likes.all():
        pitch.likes.remove(user)
    else:
        pitch.likes.add(user)

    # 🔹 Recalculate AI score after like/unlike
    pitch.ai_score = predict_score(
        pitch.description,
        pitch.likes.count(),
        pitch.comments.count()
    )
    pitch.save(update_fields=['ai_score'])

    next_url = request.META.get('HTTP_REFERER')
    if next_url:
        return redirect(next_url)
    return redirect('pitch_list')


# -------------------------
# Pitch Detail + Comments
# -------------------------
def pitch_detail(request, pk):
    pitch = get_object_or_404(Pitch, pk=pk)
    comments = pitch.comments.all().order_by('-created_at')

    if request.method == 'POST':
        if request.user.is_authenticated:
            form = CommentForm(request.POST)
            if form.is_valid():
                comment = form.save(commit=False)
                comment.pitch = pitch
                comment.user = request.user

                # 🔹 Run toxicity classifier
                is_toxic, score, probs = classify_toxicity(comment.content, threshold=0.5)
                comment.is_toxic = is_toxic
                comment.toxicity_score = score
                comment.save()

                # 🔹 Recalculate AI score after new comment
                pitch.ai_score = predict_score(
                    pitch.description,
                    pitch.likes.count(),
                    pitch.comments.count()
                )
                pitch.save(update_fields=['ai_score'])

                if is_toxic:
                    messages.warning(request, "⚠️ Your comment was flagged as toxic and saved for review.")
                else:
                    messages.success(request, "✅ Comment posted successfully!")

                return redirect('pitch_detail', pk=pitch.pk)
        else:
            return redirect('login')
    else:
        form = CommentForm()

    return render(request, 'pitches/pitch_detail.html', {
        'pitch': pitch,
        'comments': comments,
        'form': form
    })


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
    ).annotate(
        final_score=ExpressionWrapper(
            (F('ai_score') * 0.4) + (F('human_score') * 0.4) + (F('engagement_score') * 0.2),
            output_field=IntegerField()
        )
    ).order_by(
        F('final_score').desc(nulls_last=True),
        '-created_at'
    )

    # Top 3 pitches
    top_3 = qs[:3]

    # Rest of the leaderboard (from 4th onwards)
    rest = qs[3:]

    paginator = Paginator(rest, 6)  # paginate only the rest
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    return render(request, 'pitches/leaderboard.html', {
        'top_3': top_3,
        'page_obj': page_obj
    })
# -------------------------
# Delete a Pitch (Owner only)
# -------------------------
@login_required
def delete_pitch(request, pk):
    pitch = get_object_or_404(Pitch, pk=pk, user=request.user)  # ensures only owner can delete
    if request.method == "POST":
        pitch.delete()
        messages.success(request, "🗑️ Your pitch was deleted successfully!")
        return redirect("users:profile")
    return render(request, "pitches/confirm_delete_pitch.html", {"pitch": pitch})