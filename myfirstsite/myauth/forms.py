from django import forms
from .models import Profile


class AvatarForm(forms.ModelForm):
    """
        Класс формы для добавленния аватара для пользователя
    """
    class Meta:
        model = Profile
        fields = ["avatar"]
