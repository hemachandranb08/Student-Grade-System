from django import forms
from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'mark1', 'mark2', 'mark3']

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Student Name'
            }),
            'mark1': forms.NumberInput(attrs={
                'class': 'form-control'
            }),
            'mark2': forms.NumberInput(attrs={
                'class': 'form-control'
            }),
            'mark3': forms.NumberInput(attrs={
                'class': 'form-control'
            }),
        }