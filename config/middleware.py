
from django.conf import settings
from django.middleware.locale import LocaleMiddleware


# English is the default website language
# Английский — язык сайта по умолчанию
class DefaultEnglishLocaleMiddleware(LocaleMiddleware):

    def process_request(self, request):
        cookie_name = settings.LANGUAGE_COOKIE_NAME

        # Use English if no supported language is selected
        # Используем английский, если язык не выбран
        if request.COOKIES.get(cookie_name) not in ('en', 'ru'):
            request.COOKIES[cookie_name] = 'en'

        super().process_request(request)
