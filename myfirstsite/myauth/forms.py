from django import forms
from django.contrib.auth.models import User
from .models import Profile


class AvatarForm(forms.ModelForm):
    """
        Класс формы для добавленния аватара для пользователя
    """
    class Meta:
        model = Profile
        fields = ["avatar"]


class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["username", "email", "first_name", "last_name"]


class UserProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["avatar", "bio", "agreement_accepted"]