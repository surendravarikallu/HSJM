from django import forms
from .models import Job, Review

class JobPostingForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ['title', 'description', 'budget', 'location']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'feedback']
        widgets = {
            'rating': forms.Select(attrs={'class': 'block w-full rounded-md border-gray-300'}),
            'feedback': forms.Textarea(attrs={'rows': 4, 'placeholder': 'How was the student\'s performance?'}),
        }
