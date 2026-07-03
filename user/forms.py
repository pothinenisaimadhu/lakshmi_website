from django import forms    
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import profile
class UserRegisterForm(UserCreationForm):
    email= forms.EmailField()
    class Meta:
        model= User
        fields =['username','email','password1','password2']
        

class userupadateform(forms.ModelForm):
    email = forms.EmailField()
    
    class meta:
        model =User
        fields =['username','email']
        

class profileupadateform(forms.ModelForm):
    class meta:
        model =profile
        fields =['image']
        
