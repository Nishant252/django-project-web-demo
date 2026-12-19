from django.shortcuts import render
from .models import Todo

# Create your views here.

def todos():
    todos = Todo.objects.all()
    return todos


