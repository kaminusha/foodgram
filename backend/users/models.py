from django.contrib.auth.models import AbstractUser
from django.db import models


# Класс 
class User(AbstractUser):
    email = models.EmailField(
        'Электронная почта',
        unique=True,
    )
    avatar = models.ImageField(
        'Аватар',
        upload_to='users/avatars/',
        blank=True,
        null=True,
    )

USERNAME_FIELD = 'email'
REQUIRED_FIELDS = ['username', 'firstname', 'lasctname']
