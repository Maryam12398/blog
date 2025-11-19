from django import forms
from .models import Post,Author,BlogUser


class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ['name','email','phone','address']

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title','content','author','slug']
        

class SignupForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, label='Password')
    confirm_password = forms.CharField(widget=forms.PasswordInput, label="Confirm Password")

    class Meta:
        model = BlogUser
        fields = ['name','email']
    
    def clean(self):
        cleaned_data = super(SignupForm, self).clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password != confirm_password:
            raise forms.ValidationError("password do not match")