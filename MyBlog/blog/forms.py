from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import BlogPost


class BootstrapFormMixin:
    """Adds the Bootstrap 'form-control' class to every field."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.setdefault("class", "form-control")


class SignupForm(BootstrapFormMixin, UserCreationForm):
    pass


class LoginForm(BootstrapFormMixin, AuthenticationForm):
    pass


class BlogPostForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ["title", "content", "image"]
        widgets = {
            "content": forms.Textarea(attrs={"rows": 10}),
        }