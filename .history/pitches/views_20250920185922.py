from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Count, F, IntegerField, ExpressionWrapper
from django.contrib import messages

from .models import Pitch, Comment
from .forms import PitchForm, CommentForm
from .ml_toxic import classify_toxicity   # 🔹 new import


# -------------------------
# Home Page
# -------------------------
def home(request):
    return render(request, 'home.html')


# ... (unchanged code above) ...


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

                # 🔹 Run classifier
                is_toxic, score, probs = classify_toxicity(comment.content, threshold=0.5)
                comment.is_toxic = is_toxic
                comment.toxicity_score = score
                comment.save()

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
