from django import forms
from django.forms import ModelForm
from .models import Prompt,Category,Tag

class PromptForm(ModelForm):
    class Meta:
        model = Prompt
        fields = ['title', 'category', 'tags', 'description', 'prompt_text', 'favorite']
        widgets = {
            'tags': forms.CheckboxSelectMultiple,
        }

class CategoryForm(ModelForm):
    class Meta:
        model = Category
        fields = '__all__'

class TagForm(ModelForm):
    class Meta:
        model = Tag
        fields = '__all__'

class SearchForm(ModelForm):
    query = forms.CharField(
        max_length=200, 
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Search prompts...'})
    )
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        required=False,
        empty_label="All Categories",
        widget=forms.Select(attrs={'class': 'form-control'})
    )