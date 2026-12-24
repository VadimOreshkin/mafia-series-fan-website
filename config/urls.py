
from django.contrib import admin
from django.urls import path, include


urlpatterns = [
    # Admin panel / Административная панель
    path('admin/', admin.site.urls),

    # Website pages / Страницы сайта
    path('', include('pages.urls')),

    # Language switching / Переключение языка
    path('i18n/', include('django.conf.urls.i18n')),

    # User accounts / Аккаунты пользователей
    path('accounts/', include('allauth.urls')),
]
