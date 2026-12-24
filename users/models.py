
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _


# Custom user model / Собственная модель пользователя
class User(AbstractUser):
    email = models.EmailField(_("Email"), unique=True)

    # Use email instead of username for authentication
    # Используем email вместо имени пользователя для входа
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']