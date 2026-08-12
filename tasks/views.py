from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse

from .models import Task
from .forms import TaskForm


def task_list(request):

    tasks = Task.objects.all().order_by('due_date')

    if request.method == 'POST':

        form = TaskForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('task_list')

    else:
        form = TaskForm()

    return render(
        request,
        'tasks/task_list.html',
        {
            'tasks': tasks,
            'form': form
        }
    )


def complete_task(request, task_id):

    if request.method == 'POST':

        task = get_object_or_404(Task, id=task_id)

        task.is_completed = True
        task.save()

        return JsonResponse({
            'success': True
        })

    return JsonResponse({
        'success': False
    })


def delete_task(request, task_id):

    if request.method == 'POST':

        task = get_object_or_404(Task, id=task_id)

        task.delete()

        return JsonResponse({
            'success': True
        })

    return JsonResponse({
        'success': False
    })