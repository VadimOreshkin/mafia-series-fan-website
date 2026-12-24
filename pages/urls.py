
from django.urls import path

from .views import (
    home,
    mafia,
    mafia_de,
    mafia_ii,
    mafia_ii_de,
    mafia_iii,
    mafia_toc,
    rate_game,
    add_comment,
    delete_comment,
    edit_comment,
)


urlpatterns = [
    # Website pages / Страницы сайта
    path('', home, name='home'),
    path(
        'Mafia-The-City-of-Lost-Heaven-2002-fan-page/',
        mafia,
        name='mafia'
    ),
    path(
        'Mafia-Definitive-Edition-fan-page/',
        mafia_de,
        name='mafia_de'
    ),
    path('Mafia-II-fan-page/', mafia_ii, name='mafia_ii'),
    path('Mafia-II-DE-fan-page/', mafia_ii_de, name='mafia_ii_de'),
    path('Mafia-III-fan-page/', mafia_iii, name='mafia_iii'),
    path('Mafia-TOC-fan-page/', mafia_toc, name='mafia_toc'),

    # Game ratings / Оценки игр
    path('rate/<slug:slug>/', rate_game, name='rate_game'),

    # Comments and replies / Комментарии и ответы
    path('comment/<slug:slug>/', add_comment, name='add_comment'),
    path(
        'comment/<int:comment_id>/delete/',
        delete_comment,
        name='delete_comment'
    ),
    path(
        'comment/<int:comment_id>/edit/',
        edit_comment,
        name='edit_comment'
    ),
]
