from django.shortcuts import render
from .models import Movie, Reviewer

def home(request):
    movies = Movie.objects.all().prefetch_related('genres')
    context = {
        'movies': movies
    }
    return render(request, 'movies/movie_list.html', context)

def movie_detail(request, id):
    try:
        movie = Movie.objects.prefetch_related('genres', 'review_set__reviewer').get(id=id)
        context = {
            'movie': movie
        }
        return render(request, 'movies/movie_detail.html', context)
    except Movie.DoesNotExist:
        movies = Movie.objects.all().prefetch_related('genres')
        context = {
            'movies': movies,
            'error': 'Фильм не найден'
        }
        return render(request, 'movies/movie_list.html', context)

def reviewer_detail(request, id):
    try:
        reviewer = Reviewer.objects.prefetch_related('review_set__movie').get(id=id)
        context = {
            'reviewer': reviewer
        }
        return render(request, 'movies/reviewer_detail.html', context)
    except Reviewer.DoesNotExist:
        movies = Movie.objects.all().prefetch_related('genres')
        context = {
            'movies': movies,
            'error': 'Пользователь не найден'
        }
        return render(request, 'movies/movie_list.html', context)