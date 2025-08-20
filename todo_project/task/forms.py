from django import forms
from .models import Task, Tag



class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = "__all__"
        widgets = {
            "deadline": forms.DateTimeInput(attrs={
                "type": "datetime-local",
                "class": "form-control"
            }),
            "content": forms.TextInput(attrs={"class": "form-control"})
        }

class TagForm(forms.ModelForm):
    class Meta:
        model = Tag
        fields = "__all__"