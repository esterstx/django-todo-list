from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=200)  # título da tarefa
    description = models.TextField(blank=True)  # descrição da tarefa
    completed = models.BooleanField(default=False)  # status de conclusão
    created_at = models.DateTimeField(auto_now_add=True)  # data de criação
    updated_at = models.DateTimeField(auto_now=True)  # data de atualização

    # Campo de categoria
    CATEGORY_CHOICES = [
        ('Trabalho', 'Trabalho'),
        ('Estudos', 'Estudos'),
        ('Pessoal', 'Pessoal'),
        ('Outro', 'Outro'),
    ]
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default='Outro'
    )

    def __str__(self):
        return self.title
# Fim do arquivo