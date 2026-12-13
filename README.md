# Python Projects Lab

Portfólio em evolução de aplicações Python, automação de processos e qualidade de dados.

Este repositório começou como um projeto de gerenciamento de tarefas com Django e foi reorganizado para reunir ferramentas práticas. O histórico original foi preservado; os novos módulos foram adicionados durante a reorganização.

## Projetos

| Projeto | Descrição |
| --- | --- |
| [Django Todo List](projects/django-todo-list/) | Aplicação web de gerenciamento de tarefas, com Django e SQLite. |
| [File Organizer](automation/file_organizer.py) | Organização de arquivos por extensão, com prévia e proteção contra colisões. |
| [Batch Renamer](automation/batch_renamer.py) | Renomeação em lote por extensão e prefixo, com prévia. |
| [CSV Quality Audit](data_tools/csv_quality_audit.py) | Auditoria de dados CSV: valores ausentes, duplicatas e linhas fora do esquema. |

## Executar os scripts

Python 3.10+; os três scripts utilizam apenas a biblioteca padrão.

```bash
python automation/file_organizer.py ./arquivos
python automation/batch_renamer.py ./arquivos --extension txt --prefix OK_
python data_tools/csv_quality_audit.py ./dados.csv
```

As ferramentas de arquivos apresentam uma prévia por padrão. Revise os destinos antes de usar `--apply`. Use uma cópia de seus arquivos para o primeiro teste; não execute simultaneamente sobre a mesma pasta.

## Aplicação Django

```bash
cd projects/django-todo-list
python -m venv .venv
```

Ative o ambiente virtual (`.venv\Scripts\activate` no Windows ou `source .venv/bin/activate` no Linux/macOS), depois:

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Acesse http://127.0.0.1:8000/. Aplicação de estudo para execução local, não configurada para produção.

## Evolução

- Automação de relatórios e integração com APIs.
- Validação de dados e pipelines ETL.
- Testes automatizados e documentação de exemplos.

Ilda Ester — [esterstx](https://github.com/esterstx).
