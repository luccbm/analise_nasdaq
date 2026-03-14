# Big Data Analysis: NASDAQ Historical Data with PySpark

Este projeto apresenta um pipeline de engenharia de dados focado no processamento de grandes volumes de dados historicos da bolsa NASDAQ. A solucao utiliza o ecossistema Hadoop para armazenamento distribuido e Apache Spark para processamento de alta performance.

## Objetivos do Projeto
- Implementar um ambiente de Big Data funcional utilizando WSL (Windows Subsystem for Linux).
- Processar datasets financeiros estruturados armazenados no HDFS.
- Extrair metricas de volatilidade e liquidez financeira para tomada de decisao.

## Arquitetura e Tecnologias
- **Linguagem:** Python 3.12
- **Motor de Processamento:** Apache Spark (PySpark)
- **Sistema de Arquivos Distribuido:** Hadoop HDFS
- **Ambiente de Execucao:** Ubuntu no WSL com ambiente virtual isolado (venv)
- **IDE:** Visual Studio Code

## Pipeline de Dados
O script principal (analise_nasdaq_v1.py) executa as seguintes etapas:
1. **Ingestao:** Conexao e leitura de arquivos CSV a partir do cluster HDFS local (localhost:9000).
2. **Transformacao:** - Limpeza e tipagem de dados (inferencia de schema).
   - Filtro temporal para analise exclusiva do periodo de 2024.
   - Criacao de colunas calculadas: Variacao Diaria de Preco e Volume Financeiro (Turnover) em milhoes de dolares.
3. **Analise:** - Ranking das maiores altas diarias.
   - Identificacao de ativos com maior liquidez financeira.
4. **Exportacao:** Armazenamento dos resultados processados de volta ao sistema de arquivos para consumo posterior.

## Como Reproduzir
1. Certifique-se de que o Hadoop esteja operacional (start-all.sh).
2. O dataset deve estar localizado em: hdfs://localhost:9000/fiap_on/NASDAQ100_Historical_Data.csv
3. Ative o ambiente virtual e execute o script:
   ```bash
   source ~/meu_env/bin/activate
   python3 analise_nasdaq_v1.py
