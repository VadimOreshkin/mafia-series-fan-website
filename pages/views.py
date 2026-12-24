
from django.db.models import Avg, Count
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404

from .forms import RatingForm, CommentForm
from .models import Game, Rating, Comment


# Rating statistics / Статистика оценок
def get_rating_stats(game):
    return Rating.objects.filter(game=game).aggregate(
        average=Avg('score'),
        total=Count('id')
    )


# Community and personal ratings
# Общая и личная оценки игры
def get_rating_context(request, game):
    stats = get_rating_stats(game)
    user_score = None

    if request.user.is_authenticated:
        rating = Rating.objects.filter(
            game=game,
            user=request.user
        ).first()

        if rating:
            user_score = rating.score

    return {
        'game': game,
        'average': stats['average'],
        'total': stats['total'],
        'user_score': user_score
    }


# Load comments, replies and their authors
# Загружаем комментарии, ответы и их авторов
def get_comment_context(game):
    comments = Comment.objects.filter(
        game=game,
        parent__isnull=True
    ).select_related(
        'user'
    ).prefetch_related(
        'replies__user'
    ).order_by('-created_at')

    return {'comments': comments}


# Shared context for all game pages
# Общие данные для всех игровых страниц
def get_game_context(request, slug):
    game = get_object_or_404(Game, slug=slug)

    context = get_rating_context(request, game)
    context.update(get_comment_context(game))

    return context


# Website pages / Страницы сайта
def home(request):
    return render(request, 'pages/home.html')


def mafia(request):
    context = get_game_context(request, 'mafia')
    return render(request, 'pages/mafia.html', context)


def mafia_de(request):
    context = get_game_context(request, 'mafia_de')
    return render(request, 'pages/mafia_de.html', context)


def mafia_ii(request):
    context = get_game_context(request, 'mafia_ii')
    return render(request, 'pages/mafia_ii.html', context)


def mafia_ii_de(request):
    context = get_game_context(request, 'mafia_ii_de')
    return render(request, 'pages/mafia_ii_de.html', context)


def mafia_iii(request):
    context = get_game_context(request, 'mafia_iii')
    return render(request, 'pages/mafia_iii.html', context)


def mafia_toc(request):
    context = get_game_context(request, 'mafia_toc')
    return render(request, 'pages/mafia_toc.html', context)


# Create or update a game rating
# Создаём или обновляем оценку игры
def rate_game(request, slug):
    if not request.user.is_authenticated:
        return JsonResponse(
            {'error': 'Authentication required'},
            status=401
        )

    if request.method != 'POST':
        return JsonResponse(
            {'error': 'Method not allowed'},
            status=405,
            headers={'Allow': 'POST'}
        )

    game = get_object_or_404(Game, slug=slug)
    form = RatingForm(request.POST)

    if not form.is_valid():
        return JsonResponse(
            {'error': 'Invalid rating'},
            status=400
        )

    score = form.cleaned_data['score']

    Rating.objects.update_or_create(
        game=game,
        user=request.user,
        defaults={'score': score}
    )

    stats = get_rating_stats(game)

    return JsonResponse({
        'score': score,
        'average': stats['average'],
        'total': stats['total']
    })


# Publish a comment or reply
# Публикуем комментарий или ответ
def add_comment(request, slug):
    if not request.user.is_authenticated:
        return JsonResponse(
            {'error': 'Authentication required'},
            status=401
        )

    if request.method != 'POST':
        return JsonResponse(
            {'error': 'Method not allowed'},
            status=405,
            headers={'Allow': 'POST'}
        )

    game = get_object_or_404(Game, slug=slug)

    # Replies must belong to the same game and a root comment
    # Ответы разрешены только на основные комментарии этой игры
    parent_id = request.POST.get('parent_id')
    parent = None

    if parent_id:
        if not parent_id.isdecimal():
            return JsonResponse(
                {'error': 'Invalid parent'},
                status=400
            )

        parent = get_object_or_404(
            Comment,
            pk=parent_id,
            game=game,
            parent__isnull=True
        )

    form = CommentForm(request.POST)

    if not form.is_valid():
        return JsonResponse(
            {'error': 'Invalid comment'},
            status=400
        )

    # Assign the game, author and parent before saving
    # Указываем игру, автора и родителя перед сохранением
    comment = form.save(commit=False)
    comment.game = game
    comment.user = request.user
    comment.parent = parent
    comment.save()

    return JsonResponse({
        'id': comment.pk,
        'username': comment.user.username,
        'text': comment.text,
        'created_at': comment.created_at.isoformat(),
        'parent_id': comment.parent_id,
    }, status=201)


# Delete the user's own comment
# Удаляем собственный комментарий пользователя
def delete_comment(request, comment_id):
    if not request.user.is_authenticated:
        return JsonResponse(
            {'error': 'Authentication required'},
            status=401
        )

    if request.method != 'POST':
        return JsonResponse(
            {'error': 'Method not allowed'},
            status=405,
            headers={'Allow': 'POST'}
        )

    comment = get_object_or_404(
        Comment,
        pk=comment_id,
        user=request.user
    )

    comment.delete()

    return JsonResponse({'success': True})


# Edit the user's own comment
# Редактируем собственный комментарий пользователя
def edit_comment(request, comment_id):
    if not request.user.is_authenticated:
        return JsonResponse(
            {'error': 'Authentication required'},
            status=401
        )

    if request.method != 'POST':
        return JsonResponse(
            {'error': 'Method not allowed'},
            status=405,
            headers={'Allow': 'POST'}
        )

    comment = get_object_or_404(
        Comment,
        pk=comment_id,
        user=request.user
    )

    form = CommentForm(request.POST, instance=comment)

    if not form.is_valid():
        return JsonResponse(
            {'error': 'Invalid comment'},
            status=400
        )

    comment = form.save()

    return JsonResponse({
        'success': True,
        'text': comment.text,
    })
