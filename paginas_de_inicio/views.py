from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from django.db import IntegrityError
from .forms import TaskForm
from .models import Task
from django.utils import timezone
from django.contrib.auth.decorators import login_required

def v_paginadeinicio (request):
    return render(request, 'paginadeinicio.html')

def v_paginaderegistro (request):
    if request.method == 'GET':
        return render(request, 'paginaderegistro.html', {'form': UserCreationForm})
    else:
        if request.POST['password1'] == request.POST['password2']:
            try:
                user = User.objects.create_user(
                    username=request.POST['username'],
                    password=request.POST['password1']
                )
                user.save()
                login(request,user)
                return redirect('tareas')
            except IntegrityError:
                return render(
                    request, 
                    'paginaderegistro.html', 
                    {'form': UserCreationForm, 'error': 'El usuario ya existe'},
                )
        return render(
            request,
            'paginaderegistro.html',
            {'form': UserCreationForm, 'error': 'Contraseña incorrecta'},
        )

@login_required
def v_tareas(request):
    tasks = Task.objects.filter(user=request.user, datecompleted__isnull=True)
    return render(request, 'tareas.html', {'tasks':tasks, 'tipopagina':'Tareas Pendientes'})

@login_required
def v_tareas_completadas(request):
    tasks = Task.objects.filter(user=request.user, datecompleted__isnull=False).order_by('-datecompleted')
    return render(request, 'tareas.html', {'tasks': tasks, 'tipopagina':'Tareas Completadas'})

@login_required
def v_crear_tarea(request):
    if request.method == 'GET':
        return render(request, 'crear_tarea.html', {'form': TaskForm})
    else:
        try:
            form = TaskForm(request.POST)
            new_task = form.save(commit=False)
            new_task.user = request.user
            new_task.save()
            return redirect('tareas')
        except ValueError:
            return render(request, 'crear_tarea.html', {
                'form': TaskForm,
                'error': 'Ingrese tipos de datos correctos'
            })

@login_required
def v_detalle_tarea(request, task_id):
    if request.method == 'GET':
        task = get_object_or_404(Task, pk=task_id, user=request.user)
        form = TaskForm(instance=task)
        return render(request, 'detalle_tarea.html', {'task': task, 'form': form})
    else:
        try:
            task = get_object_or_404(Task, pk=task_id, user=request.user)
            form = TaskForm(request.POST, instance=task)
            form.save()
            return redirect('tareas')
        except ValueError:
            return render(request, 'detalle_tarea.html', {
                'task': task,
                'form': form,
                'error': 'Error al actualizar la tarea'
            })

@login_required
def v_completar_tarea(request, task_id):
    task = get_object_or_404(Task, pk=task_id, user=request.user)
    if request.method == 'POST':
        task.datecompleted = timezone.now()
        task.save()
        return redirect('tareas')

@login_required
def v_eliminar_tarea(request, task_id):
    task = get_object_or_404(Task, pk=task_id, user=request.user)
    if request.method == 'POST':
        task.delete()
        return redirect('tareas')

@login_required
def v_cerrarsesion(request):
    logout(request)
    return redirect('paginainicial')

def v_iniciarsesion(request):
    if request.method == 'GET':
        return render(request, 'iniciarsesion.html', {'form': AuthenticationForm})
    else:
        user = authenticate(request, username=request.POST['username'],
                      password=request.POST['password'])
        if user is None:
              return render(request, 'iniciarsesion.html', {
                  'form': AuthenticationForm,
                  'error':'Usuario o contraseña incorrecta'
                })
        else:
            login(request, user)
            return redirect('tareas')



       

        