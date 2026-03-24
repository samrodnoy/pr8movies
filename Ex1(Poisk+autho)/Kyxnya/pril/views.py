from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from .models import Author, Genre, Book
from .forms import BookForm
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm

@login_required(login_url='login/')
def home(request):
    books = Book.objects.all()
    genres = Genre.objects.all()
    authors = Author.objects.all()

    search = request.GET.get('search', '')
    if search:
        books = books.filter(
            Q(title__icontains=search) |
            Q(author__name__icontains=search) |
            Q(genres__name__icontains=search)

        )

    sort = request.GET.get('sort', 'title')
    books = books.order_by(sort)

    filter_genre = request.GET.get('filter_genres','')
    if filter_genre:
        books = books.filter(genres=filter_genre)

    filter_author = request.GET.get('filter_author', '')
    if filter_author:
        books = books.filter(author=filter_author)

    return render(request, 'home.html', {
        "books": books,
        "search": search,
        "sort": sort,
        'filter_genre': filter_genre,
        'filter_author': filter_author,
        'genres': genres,      # ← это есть?
        'authors': authors,
    })

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render (request, 'login.html',{
                "err": "Неправильный логин или пароль"
            })
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

def register_view(request):
    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('home')
    return render(request, 'register.html', {
        "form": form
    })

def book_add(request):
    form = BookForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("/")
    return render(request, 'book_add.html', {
        'form': form
    })

def book_edit(request, pk):
    book = get_object_or_404(Book, id=pk)
    form = BookForm(request.POST or None, instance=book)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("/")
    return render(request, 'book_edit.html', {
        'form': form
    })

def book_delete(request, pk):
    book = get_object_or_404(Book, id=pk)
    book.delete()
    return redirect("/")