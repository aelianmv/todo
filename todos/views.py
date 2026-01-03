from django.shortcuts import redirect, render
from django.http import HttpResponse
from .models import task
# Create your views here.

def addtask(request):
    tasks=(request.POST['task'])
    task.objects.create(task=tasks)
    return redirect('home')