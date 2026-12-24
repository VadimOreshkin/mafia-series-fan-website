
from django.contrib import admin

from .models import Game, Rating, Comment


# Register models in the admin panel
# Регистрируем модели в административной панели
admin.site.register(Game)
admin.site.register(Rating)
admin.site.register(Comment)