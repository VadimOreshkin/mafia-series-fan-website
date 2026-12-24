
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


# Register the custom user model
# Регистрируем собственную модель пользователя
admin.site.register(User, UserAdmin)