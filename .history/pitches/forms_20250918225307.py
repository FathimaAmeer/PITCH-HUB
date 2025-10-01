from django import forms
from .models import Pitch, Comment


class PitchForm(forms.ModelForm):
    class Meta:
        model = Pitch
        fields = ['title', 'description', 'video', 'thumbnail']


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']
