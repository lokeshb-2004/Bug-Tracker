from django import forms
from django.contrib.auth.models import User         #default user model
from account.models import userdata
from django_recaptcha.fields import ReCaptchaField  #reCAPTCHA field

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username','password','email']

class profile1(forms.ModelForm):
    class Meta:
        model=userdata
        fields=['door_no','street','city','pin_code','profile_pic']
    captcha = ReCaptchaField()

class UpdateForm(forms.ModelForm):
    class Meta:
        model= User
        fields = ['username', 'email']

class UpdateProfileForm(forms.ModelForm):
    class Meta:
        model = userdata
        fields = ['door_no', 'street', 'city', 'pin_code', 'profile_pic']

class forgotform(forms.Form):
    username = forms.CharField(max_length=100)
    password = forms.CharField(max_length=100, widget=forms.PasswordInput)
    re_password = forms.CharField(max_length=100, widget=forms.PasswordInput)
    def clean(self):
        cleaned_data = super().clean()
        username = cleaned_data.get('username')
        password = cleaned_data.get('password')
        re_password = cleaned_data.get('re_password')
        if username:
            try:
                User.objects.get(username=username)
            except User.DoesNotExist:
                raise forms.ValidationError('User does not exist')
        
        if password != re_password:
            raise forms.ValidationError('both password not same')
        return cleaned_data



    
