"""
URL configuration for main project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from news import views as news_views
from book_blog import views as book_views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('news_response/', news_views.news_view),
    path('books/', book_views.favorite_books),
    path('writers/', book_views.favorite_writers),
    path('about_me/', book_views.about_me_view),
    path('book_list/', book_views.book_list, name='book_list'),
    path('news_list/', news_views.news_list_view),
    path('news_list/<int:id>/', news_views.news_detail_view),
    path('book_list/<int:book_id>/', book_views.book_detail, name='book_detail'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)