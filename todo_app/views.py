from django.shortcuts import render
from .models import Todo

# Create your views here.

def todos(request):
    todos = Todo.objects.all()
    print(todos)
    return render(request, 'pages/todos.html', {'todos': todos})


def add_todo(request):
    if 'addtodo' in request.POST:
        pass
    return render(request, 'pages/add_todo.html')