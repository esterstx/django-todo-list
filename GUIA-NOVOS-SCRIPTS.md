# Ferramentas de automação e análise de dados

Python 3.10+. Os dados de campanhas são fictícios.

## Marketing Metrics

Valida o CSV e calcula impressões, cliques, conversões, investimento, receita, CTR, CPC, CPA, taxa de conversão e ROAS por canal e no total. Indicadores agregados são calculados a partir das somas, não da média dos índices. Divisão por zero resulta em `null`. Valores monetários devem usar a mesma moeda e período. Não calcula lucro nem atribui causalidade às campanhas.

```bash
python data_tools/marketing_metrics.py data_tools/examples/campaigns.csv
```

Para separador ponto e vírgula, use `--delimiter ";"`. Os números devem usar ponto decimal sem símbolos monetários.

## Excel Report Generator

Gera um arquivo XLSX com resumo por canal, totais, gráfico de conversões, dados originais e notas. Não sobrescreve arquivos existentes. Os indicadores são calculados no Python, não por fórmulas dinâmicas no Excel.

```bash
python -m pip install -r requirements-reporting.txt
python data_tools/excel_report_generator.py data_tools/examples/campaigns.csv relatorio.xlsx
```

Use outro nome para novos relatórios. Não publique planilhas confidenciais.

## Duplicate File Detector

Identifica arquivos de mesmo tamanho e hash SHA-256, incluindo subpastas. Não move nem apaga arquivos. A saída JSON informa grupos, bytes lógicos redundantes e erros de leitura. Não segue links simbólicos e evita contabilizar múltiplos nomes do mesmo inode. A estimativa lógica não garante espaço recuperável. Execute em pastas que não estejam sendo modificadas.

```bash
python automation/duplicate_file_detector.py ./arquivos
```

## Testes

```bash
python -m pip install -r requirements-reporting.txt
python -m unittest discover -s tests -v
```

Cinco testes cobrem indicadores agregados, entrada vazia, dados inválidos, geração do Excel sem sobrescrita e detecção de duplicatas sem exclusão. Revise e execute os scripts antes de apresentá-los no portfólio.
