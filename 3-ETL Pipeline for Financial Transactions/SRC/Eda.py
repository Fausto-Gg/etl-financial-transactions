import pandas as pd

# Cargar dataset (ajustá la ruta si tu carpeta se llama diferente)
df = pd.read_csv("etl_transactions_5000.csv")

print("=== DIMENSIONES ===")
print(df.shape)

print("\n=== TIPOS DE DATOS ===")
print(df.dtypes)

print("\n=== VALORES NULOS ===")
print(df.isnull().sum())

print("\n=== PRIMERAS FILAS ===")
print(df.head())

print("\n=== ESTADÍSTICAS COLUMNAS NUMÉRICAS ===")
print(df.describe(include='number'))

print("\n=== ESTADÍSTICAS COLUMNAS CATEGÓRICAS ===")
print(df.describe(include='object'))

print("\n=== DISTRIBUCIÓN DE STATUS ===")
print(df['status'].value_counts(normalize=True))

print("\n=== TOP 10 MERCHANTS ===")
print(df['merchant'].value_counts().head(10))

print("\n=== DISTRIBUCIÓN DE CANALES ===")
print(df['channel'].value_counts(normalize=True))

print("\n=== RANGO DE FECHAS ===")
print(f"Min: {df['timestamp'].min()} | Max: {df['timestamp'].max()}")
