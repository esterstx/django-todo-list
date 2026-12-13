# Automação de arquivos

Versões evoluídas dos projetos anteriores de organização e renomeação de arquivos. Os scripts exibem uma prévia por padrão e só alteram arquivos com `--apply`.

```bash
python automation/file_organizer.py ./arquivos
python automation/batch_renamer.py ./arquivos --extension txt --prefix OK_
```

Depois de revisar a prévia, acrescente `--apply` para executar. As ferramentas ignoram links simbólicos e colisões de nomes. Usam hard links para criar o destino sem sobrescrever e só depois removem o nome original. Precisam de um sistema de arquivos com suporte a hard links, como NTFS; operações que falharem são informadas no terminal. Se a remoção original falhar, ambos os nomes podem permanecer. Faça backup antes de aplicar e não execute sobre pastas compartilhadas em modificação.
