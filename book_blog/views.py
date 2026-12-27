from django.shortcuts import render
from django.http import HttpResponse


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
