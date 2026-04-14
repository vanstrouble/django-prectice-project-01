from django import forms
from .models import Project


class TaskForm(forms.Form):
    title = forms.CharField(
        label="Task title",
        max_length=100,
        widget=forms.TextInput(
            attrs={
                "class": "form-input",
                "placeholder": "Ex: Design login flow",
            }
        ),
    )
    description = forms.CharField(
        label="Description",
        widget=forms.Textarea(
            attrs={
                "class": "form-input form-textarea",
                "placeholder": "Describe the task details",
                "rows": 4,
            }
        ),
    )
    project = forms.ModelChoiceField(
        queryset=Project.objects.all(),
        label="Project",
        empty_label="Choose a project",
        widget=forms.Select(attrs={"class": "form-input"}),
    )


class ProjectForm(forms.Form):
    name = forms.CharField(
        label="Project name",
        max_length=100,
        widget=forms.TextInput(
            attrs={
                "class": "form-input",
                "placeholder": "Ex: Mobile App",
            }
        ),
    )
