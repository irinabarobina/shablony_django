from django.urls import path
from . import views

app_name = 'catalog'
urlpatterns = [
    path('', views.book_detail, name='book_detail'),
    path('dogs/', views.dogs, name='dogs'),
]
