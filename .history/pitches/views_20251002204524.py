# pitches/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Count, F, IntegerField, ExpressionWrapper
from django.contrib import messages

from .models import Pitch, Comment
from .forms import PitchForm, CommentForm
from .ml_toxic import classify_toxicity
from .ml_scoring import predict_score


# ... existing code ...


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
