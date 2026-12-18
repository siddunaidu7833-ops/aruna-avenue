from django import forms
class RegisterForm(forms.Form):
    username = forms.CharField(max_length=100)
    password = forms.CharField(max_length=100,widget=forms.PasswordInput)
    email = forms.EmailField()
     
    def clean_username(self):
        uname=self.cleaned_data['username']
        if len(uname)<5:
            raise forms.ValidationError('username must be 5 char long')
        return uname
class LoginForm(forms.Form):
    username = forms.CharField(max_length=100)
    password = forms.CharField(max_length=100,widget=forms.PasswordInput)
    