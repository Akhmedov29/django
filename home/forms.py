from django import forms
from django.forms import ModelForm
from .models import Decision


class DecisionUpdateForm(ModelForm):
    class Meta:
        model = Decision
        fields = [
            "title",
            "description",
            "mood",
            "importance",
            "decision_date",
            "result",
            "is_successful",
        ]
        widgets = {
            "title": forms.TextInput(
                attrs={"class": "dark-input", "placeholder": "Sarlavhani kiriting"}
            ),
            "description": forms.Textarea(
                attrs={
                    "class": "dark-textarea",
                    "placeholder": "Tavsif yozing",
                    "rows": 4,
                }
            ),
            "result": forms.Textarea(
                attrs={
                    "class": "dark-textarea",
                    "placeholder": "Natija haqida yozing",
                    "rows": 4,
                }
            ),
            "mood": forms.Select(attrs={"class": "dark-input"}),
            "importance": forms.NumberInput(attrs={"class": "dark-input"}),
            "decision_date": forms.DateInput(
                attrs={"class": "dark-input", "type": "date"}
            ),
            "is_successful": forms.CheckboxInput(
                attrs={"class": "dark-checkbox"}
            ),
        }
