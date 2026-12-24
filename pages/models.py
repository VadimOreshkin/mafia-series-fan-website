
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models


# Game information / Информация об игре
class Game(models.Model):
    title = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.title


# User game rating / Оценка игры пользователем
class Rating(models.Model):
    game = models.ForeignKey(Game, on_delete=models.CASCADE)
    score = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(10)]
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    class Meta:
        constraints = [
            # One rating per user and game
            # Одна оценка от пользователя на игру
            models.UniqueConstraint(
                fields=['game', 'user'],
                name='unique_user_game_rating'
            ),

            # Only scores from 1 to 10
            # Только оценки от 1 до 10
            models.CheckConstraint(
                condition=models.Q(score__gte=1, score__lte=10),
                name='valid_rating_range'
            ),
        ]


# Game comments / Комментарии к игре
class Comment(models.Model):
    game = models.ForeignKey(Game, on_delete=models.CASCADE)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    text = models.TextField(max_length=2000)
    created_at = models.DateTimeField(auto_now_add=True)

    # Link a reply to its parent comment
    # Связываем ответ с родительским комментарием
    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='replies'
    )
