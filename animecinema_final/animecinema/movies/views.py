from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Anime, Comment, Rating, Watchlist
from django.db import models


def home(request):
    featured = Anime.objects.all()[:3]
    return render(request, 'movies/index.html', {'featured': featured})


GENRES = ['Action', 'Fantasy', 'Sports', 'Drama', 'Horror', 'Psychological', 'Romance', 'Adventure', 'Mystery']

def movie_list(request):
    genre = request.GET.get('genre')
    query = request.GET.get('q')
    anime_list = Anime.objects.all()
    if genre:
        anime_list = anime_list.filter(genre__icontains=genre)
    if query:
        anime_list = anime_list.filter(
            models.Q(title__icontains=query) | models.Q(genre__icontains=query)
        )
    return render(request, 'movies/movies.html', {
        'anime_list': anime_list,
        'selected_genre': genre,
        'genres': GENRES,
        'query': query,
    })

def movie_detail(request, slug):
    anime = get_object_or_404(Anime, slug=slug)
    comments = anime.comments.select_related('user').order_by('-created_at')
    user_rating = None
    in_watchlist = False
    avg_rating = None

    if request.user.is_authenticated:
        try:
            user_rating = Rating.objects.get(anime=anime, user=request.user).score
        except Rating.DoesNotExist:
            pass
        in_watchlist = Watchlist.objects.filter(user=request.user, anime=anime).exists()

    all_ratings = anime.ratings.all()
    if all_ratings.exists():
        avg_rating = round(sum(r.score for r in all_ratings) / all_ratings.count(), 1)

    return render(request, 'movies/detail.html', {
        'anime': anime,
        'comments': comments,
        'user_rating': user_rating,
        'in_watchlist': in_watchlist,
        'avg_rating': avg_rating,
    })


@login_required
def post_comment(request, slug):
    anime = get_object_or_404(Anime, slug=slug)
    if request.method == 'POST':
        text = request.POST.get('text', '').strip()
        if text:
            Comment.objects.create(anime=anime, user=request.user, text=text)
            messages.success(request, 'Comment posted!')
        else:
            messages.error(request, 'Comment cannot be empty.')
    return redirect('movie_detail', slug=slug)


@login_required
def rate_anime(request, slug):
    anime = get_object_or_404(Anime, slug=slug)
    if request.method == 'POST':
        score = request.POST.get('score')
        if score and score.isdigit() and 1 <= int(score) <= 5:
            Rating.objects.update_or_create(
                anime=anime, user=request.user,
                defaults={'score': int(score)},
            )
            messages.success(request, 'Rating saved!')
    return redirect('movie_detail', slug=slug)


@login_required
def toggle_watchlist(request, slug):
    anime = get_object_or_404(Anime, slug=slug)
    obj, created = Watchlist.objects.get_or_create(user=request.user, anime=anime)
    if not created:
        obj.delete()
        messages.info(request, f'Removed {anime.title} from your watchlist.')
    else:
        messages.success(request, f'Added {anime.title} to your watchlist!')
    return redirect(request.META.get('HTTP_REFERER', 'home'))


@login_required
def watchlist_view(request):
    entries = Watchlist.objects.filter(user=request.user).select_related('anime')
    return render(request, 'movies/watchlist.html', {'entries': entries})


def upcoming(request):
    return render(request, 'movies/upcoming.html')


def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome, {user.username}!')
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'movies/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            messages.success(request, f'Welcome back, {form.get_user().username}!')
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'movies/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('home')

@login_required
def edit_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id, user=request.user)
    if request.method == 'POST':
        text = request.POST.get('text', '').strip()
        if text:
            comment.text = text
            comment.save()
            messages.success(request, 'Comment updated!')
        else:
            messages.error(request, 'Comment cannot be empty.')
    return redirect('movie_detail', slug=comment.anime.slug)


@login_required
def delete_comment(request, comment_id):
    if request.user.is_staff:
        comment = get_object_or_404(Comment, id=comment_id)
    else:
        comment = get_object_or_404(Comment, id=comment_id, user=request.user)
    slug = comment.anime.slug
    comment.delete()
    messages.success(request, 'Comment deleted.')
    return redirect('movie_detail', slug=slug)