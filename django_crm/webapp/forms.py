from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User


# Register User Form
class RegisterUserForm(UserCreationForm):
    """Form for registering a new user."""

    email = forms.EmailField()

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]


# Login User Form
class LoginUserForm(AuthenticationForm):
    """Form for logging in an existing user."""

    username = forms.CharField(label="Username", max_length=150)
    password = forms.CharField(label="Password", widget=forms.PasswordInput)
    remember_me = forms.BooleanField(required=False, initial=False, label="Remember Me")
