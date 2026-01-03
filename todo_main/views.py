from django.shortcuts import render
from todos.models import task
def home(request):
    tasks = task.objects.filter(is_completed=False).order_by('-updated_at')
    print(tasks)
    context = {
        'taskkey' : tasks
    }

    return render(request,'home.html',context ) 