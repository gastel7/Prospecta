from django import forms
from django.contrib.auth.models import User


class InscriptionForm(forms.Form):
    last_name = forms.CharField(label="Nom", max_length=150, widget= forms.TextInput(attrs={'placeholder': 'Dupont'}))
    first_name = forms.CharField(label="Prénom", max_length=150, widget= forms.TextInput(attrs={'placeholder': 'Jean'}))
    email = forms.EmailField(label="Email",  widget= forms.EmailInput(attrs={'placeholder': 'email@example.com'}))
    telephone = forms.CharField(label="Téléphone", max_length=30, widget= forms.TextInput(attrs={'placeholder': '+242 06 123 4567'}))
    password = forms.CharField(label="Mot de passe", widget=forms.PasswordInput(attrs={'placeholder': '⋇⋇⋇⋇⋇⋇⋇⋇⋇⋇⋇⋇'}))
    password2 = forms.CharField(label="Confirmer le mot de passe", widget=forms.PasswordInput(attrs={'placeholder': '⋇⋇⋇⋇⋇⋇⋇⋇⋇⋇⋇⋇'}))

    # Vérifie que l'email n'est pas déjà pris
    def clean_email(self):
        email = self.cleaned_data['email'].lower()
        if User.objects.filter(username=email).exists():
            raise forms.ValidationError("Cet email est déjà utilisé.")
        return email

    # Vérifie que les 2 mots de passe sont identiques
    def clean(self):
        data = super().clean()
        if data.get('password') != data.get('password2'):
            self.add_error('password2', "Les mots de passe ne sont pas identiques.")
        return data


class ConnexionForm(forms.Form):
    email = forms.EmailField(label="Email", widget= forms.EmailInput(attrs={'placeholder': 'email@example.com'}))
    password = forms.CharField(label="Mot de passe", widget=forms.PasswordInput(attrs={'placeholder': '⋇⋇⋇⋇⋇⋇⋇⋇⋇⋇⋇⋇'}))

    widgets = {
        'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Jean'}),
        'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Dupont'}),
        'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'email@example.com'}),
        'tel': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+242 06 123 4567'}),
    }