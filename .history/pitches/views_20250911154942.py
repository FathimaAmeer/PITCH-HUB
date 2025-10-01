# pitches/views.py (add this import at top if not present)
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Pitch
from .forms import PitchForm

# ... your existing create_pitch and pitch_list views ...

@login_required
def toggle_like(request, pk):
    """
    Toggle like/unlike for pitch with primary key `pk`.
    Expects POST. Redirects back to referring page or pitch list.
    """
    if request.method != 'POST':
        return redirect('pitch_list')

    pitch = get_object_or_404(Pitch, pk=pk)
    user = request.user

    if user in pitch.likes.all():
        pitch.likes.remove(user)
    else:
        pitch.likes.add(user)

    # Redirect back to page that sent the request (if available)
    next_url = request.META.get('HTTP_REFERER')
    if next_url:
        return redirect(next_url)
    return redirect('pitch_list')
