from django.urls import path
from .views import home_page, books, cars, person, films, fruits

urlpatterns = [
    path('', home_page, name='home_page'),
    path('cars/', cars, name='cars'),
    path('books/', books, name='books'),
    path('person/', person, name='person'),
    path('films/', films, name='films'),
    path('fruits/', fruits, name='fruits'),
]