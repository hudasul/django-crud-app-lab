from django import forms
from .models import Cat, Vet

class CatForm(forms.ModelForm):
    class Meta:
        model = Cat
        fields = ["name", "age"]

class VetForm(forms.ModelForm):
    class Meta:
        model =  Vet
        fields = ['name', 'years_of_experince','cat']      