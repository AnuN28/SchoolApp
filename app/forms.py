from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class SignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username','first_name','last_name','email', 'password1', 'password2']

from django import forms

class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)

from app.models import School
class AddSchoolForm(forms.ModelForm):
    class Meta:
        model=School
        fields='__all__'

from app.models import Student
class StudentForm(forms.ModelForm):
    class Meta:
        model=Student
        fields = ['name', 'age', 'place']
