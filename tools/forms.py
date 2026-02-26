from django import forms
from tools.models import AITool
from news.models import Comment


class AIToolForm(forms.ModelForm):
    class Meta:
        model = AITool
        fields = ['name', 'company', 'category', 'description', 'website']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Tool name'}),
            'company': forms.TextInput(attrs={'placeholder': 'Company name'}),
            'category': forms.TextInput(attrs={'placeholder': 'Category'}),
            'description': forms.Textarea(attrs={'placeholder': 'Detailed description', 'rows': 4}),
            'website': forms.URLInput(attrs={'placeholder': 'https://example.com'}),
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['author', 'email', 'text']
        widgets = {
            'author': forms.TextInput(attrs={'placeholder': 'Your name', 'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Your email', 'class': 'form-control'}),
            'text': forms.Textarea(attrs={'placeholder': 'Your feedback...', 'rows': 3, 'class': 'form-control'}),
        }
