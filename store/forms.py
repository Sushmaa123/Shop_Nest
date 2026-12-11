from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

class SignUpForm(UserCreationForm):
    email=forms.EmailField(required=True,widget=forms.EmailInput(attrs={"placeholder":"you@example.com"}))
    class Meta:
        model=User
        fields=("username","email","password1","password2")

class SignInForm(AuthenticationForm):
    username=forms.CharField(widget=forms.TextInput(attrs={"placeholder":"Your username","autofocus":True}))
    password=forms.CharField(widget=forms.PasswordInput(attrs={"placeholder":"Your password"}))

class ProfileForm(forms.ModelForm):
    class Meta:
        model=User
        fields=("username","first_name","last_name","email")
