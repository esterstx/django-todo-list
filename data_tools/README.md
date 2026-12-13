# CSV Quality Audit

Auditoria local de arquivos CSV em UTF-8. Não altera a entrada nem envia dados a serviços externos.

```bash
python data_tools/csv_quality_audit.py data_tools/examples/customers.csv
```

Para separador ponto e vírgula, use `--delimiter ";"`. A saída JSON contabiliza linhas de largura incorreta, duplicatas exatas e valores vazios nas linhas de largura válida. Uma linha de largura válida não implica que os dados estejam corretos. Não detecta automaticamente tipos ou regras de negócio. A identificação de duplicatas usa memória proporcional ao número de linhas distintas.

A amostra é fictícia e contém cinco linhas: uma fora do esquema, uma duplicata e valores ausentes.
