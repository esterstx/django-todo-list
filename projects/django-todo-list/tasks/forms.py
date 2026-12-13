from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'completed', 'category']  # adicionamos description e category
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Nova tarefa...'}),
            'description': forms.Textarea(attrs={'placeholder': 'Descrição (opcional)', 'rows': 2}),
            'category': forms.Select(),  # dropdown para categorias
        }
        labels = {
            'title': '',
            'description': '',
            'completed': 'Concluída',
            'category': 'Categoria',
        }
        help_texts = {
            'title': 'Insira o título da tarefa.',
        }
        error_messages = {
            'title': {
                'max_length': 'O título é muito longo.',
                'required': 'O título é obrigatório.',
            },
        }
# Fim do arquivo