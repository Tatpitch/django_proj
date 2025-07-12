from django.db import models
import os
from django.contrib.auth.models import User


def user_avatar_path(instance: "Profile", filename: str) -> str:
    return 'avatars/user_{pk}/{filename}'.format(
        pk=instance.user.pk,
        filename=filename,
    )


class Profile(models.Model):
    """
    модель для расширения стандартной модели User
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(max_length=500, blank=True)
    agreement_accepted = models.BooleanField(default=False)
    avatar = models.ImageField(
        upload_to=user_avatar_path,
        blank=True,null=True
    )

