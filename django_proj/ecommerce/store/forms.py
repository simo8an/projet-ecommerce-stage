from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

class ContactForm(forms.Form):
    name = forms.CharField(label="Nom", max_length=100, widget=forms.TextInput(attrs={'placeholder': 'Votre nom'}))
    email = forms.EmailField(label="Email", widget=forms.EmailInput(attrs={'placeholder': 'Votre email'}))
    subject = forms.CharField(label="Sujet", max_length=150, widget=forms.TextInput(attrs={'placeholder': 'Sujet'}))
    message = forms.CharField(label="Message", widget=forms.Textarea(attrs={'placeholder': 'Votre message'}))

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, label="Email")
    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2") 