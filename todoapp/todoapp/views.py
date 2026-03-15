from django.shortcuts import render,redirect
from .models import Task
from .forms import TaskForm,RegisterForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login

def register(request):

    form = RegisterForm()

    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request,user)
            return redirect('dashboard')

    return render(request,'register.html',{'form':form})


@login_required
def dashboard(request):

    tasks = Task.objects.filter(user=request.user)

    form = TaskForm()

    if request.method == "POST":
        form = TaskForm(request.POST)

        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('dashboard')

    return render(request,'dashboard.html',{
        'tasks':tasks,
        'form':form
    })


@login_required
def delete_task(request,id):
    task = Task.objects.get(id=id)
    task.delete()
    return redirect('dashboard')