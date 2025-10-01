# pitches/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Pitch, Comment
from .forms import PitchForm, CommentForm


# ✅ Create a new pitch
@login_required
def create_pitch(request):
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


# ✅ Show all pitches
def pitch_list(request):
    pitches = Pitch.objects.all().order_by('-created_at')
    return render(request, 'pitches/pitch_list.html', {'pitches': pitches})


# ✅ Like / Unlike a pitch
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

    next_url = request.META.get('HTTP_REFERER')
    if next_url:
        return redirect(next_url)
    return redirect('pitch_list')


# ✅ Pitch detail page with comments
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
                comment.save()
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
