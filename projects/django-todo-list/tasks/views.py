from django.shortcuts import render, redirect
from .models import Task
from .forms import TaskForm

def home(request):
    tasks = Task.objects.all().order_by('-created_at')  # pega todas as tarefas
    form = TaskForm()  # cria o formulário vazio

    if request.method == 'POST':
        form = TaskForm(request.POST)  # preenche o formulário com os dados enviados
        if form.is_valid():
            form.save()              # salva a nova tarefa no banco
            return redirect('home')  # atualiza a página

    context = {'tasks': tasks, 'form': form}
    return render(request, 'tasks/home.html', context)
def toggle_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.completed = not task.completed  # inverte o status de conclusão
    task.save()
    return redirect('home') 
def delete_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.delete()  # deleta a tarefa
    return redirect('home')