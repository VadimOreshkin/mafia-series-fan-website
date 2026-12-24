
from django import forms

from .models import Rating, Comment


# Game rating form / Форма оценки игры
class RatingForm(forms.ModelForm):
    class Meta:
        model = Rating
        fields = ['score']


# Comment and reply form
# Форма комментария и ответа
class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
