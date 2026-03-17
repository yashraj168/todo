from django.shortcuts import render
from todo.models import Task

def home(request):
    tasks = Task.objects.filter(is_completed = False).order_by('-updated_at') #if i have to False then not completed task is coming but True then completed task is coming
    completed_Task = Task.objects.filter(is_completed = True)
    context ={
        'tasks123':tasks,
        'completed_Task':completed_Task
    }
    return render(request,'home.html',context)