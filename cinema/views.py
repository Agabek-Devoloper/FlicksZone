# cinema/views.py

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .models import Movie, Genre
from .forms import CommentForm

def movie_list(request):
    genre_id = request.GET.get('genre')
    genres = Genre.objects.all()

    if genre_id:
        movies = Movie.objects.filter(genre_id=genre_id)
        selected_genre = get_object_or_404(Genre, id=genre_id)
    else:
        movies = Movie.objects.all()
        selected_genre = None

    return render(request, 'cinema/list.html', {
        'movies': movies,
        'genres': genres,
        'selected_genre': selected_genre
    })


def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.movie = movie
            comment.save()
            return redirect('movie_detail', pk=pk)
    else:
        form = CommentForm()

    comments = movie.comments.all().order_by('-created_at')

    return render(request, 'cinema/detail.html', {
        'movie': movie,
        'form': form,
        'comments': comments
    })


@login_required
def edit_profile(request):
    user = request.user

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')

        user.username = username
        user.email = email
        user.save()

        return redirect('cinema:movie_list')

    return render(request, 'cinema/edit_profile.html', {'user': user})


@login_required
def profile(request):
    return render(request, 'cinema/profile.html')


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'cinema/register.html', {'form': form})


def genre_list(request):
    genres = Genre.objects.all()
    return render(request, 'cinema/genre_list.html', {'genres': genres})
