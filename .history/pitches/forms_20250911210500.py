from django import forms
from .models import Pitch, Comment


class PitchForm(forms.ModelForm):
    class Meta:
        model = Pitch
        fields = ['title', 'description', 'video', 'thumbnail']


# NEW: CommentForm
class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Write your comment here...'}),
        }
