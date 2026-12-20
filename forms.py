from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Article, Profile

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, label="ایمیل")
    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")
        labels = {"username": "نام کاربری"}
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
            Profile.objects.get_or_create(user=user)
        return user

class ProfileForm(forms.ModelForm):
    first_name = forms.CharField(max_length=150, required=False, label="نام")
    last_name = forms.CharField(max_length=150, required=False, label="نام خانوادگی")
    class Meta:
        model = Profile
        fields = ("first_name", "last_name", "bio")
        labels = {"bio": "درباره من"}

class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ("title", "summary", "category", "content", "status")
        widgets = {"content": forms.Textarea(attrs={"rows": 14})}
