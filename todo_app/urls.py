from django.urls import path
from .views import *

urlpatterns = [
    path('', todos, name='todos'),
    path('add_todo/', add_todo, name='add_todo')
]
