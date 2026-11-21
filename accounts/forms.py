from django import forms #Used to create HTML forms in Python.
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile #Imports your custom Profile model from models.py.

class RegisterForm(UserCreationForm):
    role = forms.ChoiceField(
        choices=[
            ('customer', 'Customer'),
            ('provider', 'Provider')
        ]
    )
    class Meta:                     #Special Django class. tells django Which model this form is connected to, Which fields to show
        model = User                #Form will save data into User table.
        fields = [
            'username',
            'email',
            'role',
            'password1',
            'password2'
        ]

class ProviderProfileForm(forms.ModelForm):         
    class Meta:
        model = Profile
        fields = [
            'phone',
            'society',
            'category',
            'price_per_visit',
            'experience_years',
            'is_available'
        ]
        labels = {
            'price_per_visit': 'Hourly Rate (₹/hour)' #Changes field display name. since uper change karte to it would be a hustle as db connected already
        }

"""
class MyForm(forms.Form): 
Manual fields
No database connection

class MyForm(forms.ModelForm):
Linked to model
Can directly save to database
"""