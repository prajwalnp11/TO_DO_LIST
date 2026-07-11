from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

def index(request):
    if request.method == 'POST':
        task_title = request.POST.get('title')
        task_due = request.POST.get('due_date') # Grab the time from the form

        if task_title:
            # Create the task in memory first
            new_task = Task(title=task_title)
            
            # If the user actually picked a time, attach it
            if task_due: 
                new_task.due_date = task_due
                
            # Now save it to the database!
            new_task.save() 
            
        return redirect('/')

    tasks = Task.objects.all() 
    return render(request, 'tasks/list.html', {'tasks': tasks})

def complete_task(request, pk):
    task = get_object_or_404(Task, id=pk)
    task.complete = True
    task.save()
    return redirect('/')