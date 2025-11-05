from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # rota principal
    path('toggle/<int:task_id>/', views.toggle_task, name='toggle_task'),  # marcar/desmarcar
    path('delete/<int:task_id>/', views.delete_task, name='delete_task'),  # deletar tarefa
]