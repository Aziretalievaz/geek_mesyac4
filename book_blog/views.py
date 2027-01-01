from django.shortcuts import render
from django.http import HttpResponse
from .models import Book
from django.shortcuts import get_object_or_404


# Create your views here.


def favorite_books(request):
    return HttpResponse(
'Мои любимые книги: Буратино, Преступление и наказание, '
'Шерлок Холмс, 1984, Алхимик'
)

def favorite_writers(request):
    return HttpResponse(
'Мои любимые писатели: Достоевский, Алыкул Осмонов, '
'Али Мухаммед, Ф.Емельяненко, Ч.Айтматов'
)



def about_me_view(request):
    return HttpResponse('Привет меня зовут Азим, в айти я 4 месяца, всегда хотел попробовать себя в Айти')


def book_list(request):
    books = Book.objects.all()

    return render(request, 'book_list.html', {
        'books': books
    })

def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)

    return render(request, 'books_detail.html', {
        'book': book
    })