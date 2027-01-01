from django import forms

class UserForm(forms.Form):
    name = forms.CharField(max_length=100)
    age = forms.IntegerField()
    phone = forms.IntegerField()
    address = forms.CharField(max_length=100)
    password = forms.CharField(max_length=100)
    confirm_password = forms.CharField(max_length=100)