from django.shortcuts import redirect, render
from django.http import HttpResponse
from .models import Task

# Create your views here.
def addTask(request):
    task1 = request.POST['task']
    Task.objects.create(task = task1)
    return redirect('home')
