from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Count, F, IntegerField, ExpressionWrapper

from .models import Pitch, Comment
from .forms import PitchForm, CommentForm
from mlmodule.tasks import classify_comment   # ✅ ML task import


@login_required
def create_pitch(request):
    """Create a new pitch."""
    if request.method == 'POST':
        form = PitchForm(request.POST, request.FILES)
        if form.is_valid():
            pitch = form.save(commit=False)
            pitch.user = request.user
            pitch.save()
            return redirect('pitch_list')
    else:
        form = PitchForm()
    return render(request, 'pitches/create_pitch.html', {'form': form})


def pitch_list(request):
    """Show all pitches in reverse chronological order."""
    pitches = Pitch.objects.all().order_by('-created_at')
    return render(request, 'pitches/pitch_list.html', {'pitches': pitches})


@login_required
def toggle_like(request, pk):
    """Like/unlike a pitch."""
    if request.method != 'POST':
        return redirect('pitch_list')

    pitch = get_object_or_404(Pitch, pk=pk)
    user = request.user

    if user in pitch.likes.all():
        pitch.likes.remove(user)
    else:
        pitch.likes.add(user)

    next_url = request.META.get('HTTP_REFERER')
    if next_url:
        return redirect(next_url)
    return redirect('pitch_list')


def pitch_detail(request, pk):
    """Show pitch details, comments, and handle new comments."""
    pitch = get_object_or_404(Pitch, pk=pk)
    comments = pitch.comments.all().order_by('-created_at')

    if request.method == 'POST':
        if request.user.is_authenticated:
            form = CommentForm(request.POST)
            if form.is_valid():
                comment = form.save(commit=False)
                comment.pitch = pitch
                comment.user = request.user
                comment.save()

                # ✅ Send to Celery for ML toxicity classification
                classify_comment.delay(comment.id)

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


def leaderboard(request):
    """
    Leaderboard:
    - Annotates each Pitch with likes_count and comments_count.
    - Computes a 'score' (example: likes * 2 + comments * 1).
    - Orders by score desc, then likes, then comments.
    - Paginates results (10 per page).
    """
    qs = Pitch.objects.annotate(
        likes_count=Count('likes', distinct=True),
        comments_count=Count('comments', distinct=True),
    ).annotate(
        # score = 2 * likes + 1 * comments (weights can be tuned)
        score=ExpressionWrapper(F('likes_count') * 2 + F('comments_count'),
                                output_field=IntegerField())
    ).order_by('-score', '-likes_count', '-comments_count', '-created_at')

    # Paginate (10 per page)
    paginator = Paginator(qs, 10)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    return render(request, 'pitches/leaderboard.html', {
        'page_obj': page_obj
    })
