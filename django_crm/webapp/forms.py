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


class CustomerForm(forms.Form):
    """Form for creating or updating a customer."""

    first_name = forms.CharField(max_length=100, required=True)
    last_name = forms.CharField(max_length=100, required=True)
    email = forms.EmailField(max_length=100, required=True)
    phone = forms.CharField(max_length=15, required=True)
    address = forms.CharField(max_length=255, required=False)
    country = forms.CharField(max_length=100, required=False)