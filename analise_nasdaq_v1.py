from pyspark.sql import SparkSession
from pyspark.sql.functions import col, year

# 1. Inicia a sessão
spark = SparkSession.builder     .appName("AnaliseNasdaqStartup")     .getOrCreate()

# 2. Leitura
path = "hdfs://localhost:9000/fiap_on/NASDAQ100_Historical_Data.csv"
df = spark.read.csv(path, header=True, inferSchema=True)

# 3. Processamento
print("Exibindo estrutura das colunas:")
df.printSchema()

print("Ordenando e filtrando dados...")
df_recent = df.orderBy("Date").filter(year(col("Date")) >= 2024)

# 4. Ação (Onde o Spark realmente trabalha)
df_recent.show(5)

# 5. Finalização (ÚNICA VEZ)
print("Processamento concluído com sucesso!")
spark.stop()
