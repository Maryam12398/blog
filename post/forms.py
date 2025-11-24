
from django import forms
from .models import Post,Author,BlogUser,comment


class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ['name','email','phone','address']

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title','content','author', 'tags', 'slug']
        widgets = {
            'tags': forms.CheckboxSelectMultiple(),
            
        }
class SignupForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, label="Password")
    confirm_password = forms.CharField(widget=forms.PasswordInput, label="Confirm Password")

    class Meta:
        model = BlogUser
        fields = ['username', 'email', 'name']

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password != confirm_password:
            raise forms.ValidationError("Passwords do not match")

        return cleaned_data

class CommentForm(forms.ModelForm):
    class Meta:
        model = comment
        fields = ['comment_text', 'tags']