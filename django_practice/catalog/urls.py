from django.urls import path
from . import views

app_name = 'catalog'
urlpatterns = [
    path('', views.book_detail, name='book_detail'),
    path('books/', views.book_list, name='book_list'),
    path('books/<int:book_id>/', views.book_detail, name='book_by_id'),
    path('dogs/', views.dogs, name='dogs'),
]
