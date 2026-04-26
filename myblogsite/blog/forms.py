
from django import forms

class SignupForm(forms.Form):
    name = forms.CharField(label='Your name', max_length=100)
    email = forms.EmailField(label='Your email')
    contact = forms.CharField(label='Your contact number', max_length=100)
    password = forms.CharField(label="Your password", max_length=100)

class LoginForm(forms.Form):
    email = forms.EmailField(label='Your email')
    password = forms.CharField(label="Your password", max_length=100)
