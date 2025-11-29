from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from .models import Order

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

class PaymentInfoForm(forms.Form):
    card_number = forms.CharField(
        label="Numéro de carte", 
        max_length=19,  # Increased to allow spaces
        widget=forms.TextInput(attrs={
            'placeholder': 'Numéro de carte',
            'class': 'form-control',
            'pattern': '[0-9\s]{13,19}'
        })
    )
    expiration_date = forms.CharField(
        label="Date d'expiration (MM/AA)", 
        max_length=5, 
        widget=forms.TextInput(attrs={
            'placeholder': 'MM/AA',
            'class': 'form-control',
            'pattern': '[0-9]{2}/[0-9]{2}'
        })
    )
    cvv = forms.CharField(
        label="CVV", 
        max_length=4, 
        widget=forms.PasswordInput(attrs={
            'placeholder': 'CVV',
            'class': 'form-control',
            'pattern': '[0-9]{3,4}'
        })
    )
    
    def clean_card_number(self):
        """Clean and validate card number"""
        card_number = self.cleaned_data.get('card_number')
        # Remove spaces and non-digits
        card_number = ''.join(filter(str.isdigit, card_number))
        if len(card_number) < 13 or len(card_number) > 19:
            raise forms.ValidationError("Le numéro de carte doit contenir entre 13 et 19 chiffres.")
        return card_number
    
    def clean_expiration_date(self):
        """Clean and validate expiration date"""
        expiration_date = self.cleaned_data.get('expiration_date')
        
        # Remove any non-digit characters except /
        expiration_date = ''.join(c for c in expiration_date if c.isdigit() or c == '/')
        
        # If there's a slash, split and process
        if '/' in expiration_date:
            parts = expiration_date.split('/')
            if len(parts) == 2:
                month_str = parts[0]
                year_str = parts[1]
            else:
                raise forms.ValidationError("La date d'expiration doit être au format MM/AA.")
        else:
            # No slash, assume first 2 digits are month, last 2 are year
            if len(expiration_date) != 4:
                raise forms.ValidationError("La date d'expiration doit être au format MM/AA.")
            month_str = expiration_date[:2]
            year_str = expiration_date[2:]
        
        # Validate month
        try:
            month = int(month_str)
            if month < 1 or month > 12:
                raise forms.ValidationError("Le mois doit être entre 01 et 12.")
        except ValueError:
            raise forms.ValidationError("Le mois doit être un nombre valide.")
        
        # Validate year
        try:
            year = int(year_str)
            if year < 0 or year > 99:
                raise forms.ValidationError("L'année doit être entre 00 et 99.")
        except ValueError:
            raise forms.ValidationError("L'année doit être un nombre valide.")
        
        # Check if card is expired (assuming 20xx years)
        current_year = 24  # 2024
        if year < current_year:
            raise forms.ValidationError("La carte a expiré.")
        
        return f"{month:02d}/{year:02d}"
    
    def clean_cvv(self):
        """Clean and validate CVV"""
        cvv = self.cleaned_data.get('cvv')
        # Remove non-digits
        cvv = ''.join(filter(str.isdigit, cvv))
        if len(cvv) < 3 or len(cvv) > 4:
            raise forms.ValidationError("Le CVV doit contenir 3 ou 4 chiffres.")
        return cvv