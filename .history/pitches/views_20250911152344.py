from django.shortcuts import render, redirect
from .models import Pitch
from .forms import PitchForm
from django.contrib.auth.decorators import login_required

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


def pitch_list(request):
    pitches = Pitch.objects.all().order_by('-created_at')
    return render(request, 'pitches/pitch_list.html', {'pitches': pitches})
