// Seleciona todos os checkboxes das tarefas
const checkboxes = document.querySelectorAll('.task-checkbox');

checkboxes.forEach((checkbox) => {
    checkbox.addEventListener('change', function() {
        const listItem = this.closest('li'); // pega o <li> da tarefa

        if (this.checked) {
            listItem.classList.add('completed'); // adiciona risca
        } else {
            listItem.classList.remove('completed'); // remove risca
        }

        // Atualiza o servidor (opcional: envia um fetch para atualizar a tarefa no banco)
        const taskId = this.dataset.id;

        fetch(`/toggle/${taskId}/`, {
            method: 'GET',
        });
    });
});
// ...existing code...