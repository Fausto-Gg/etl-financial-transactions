import sqlite3
import pandas as pd

DB_PATH = "transactions.db"

conn = sqlite3.connect(DB_PATH)

# Listar tablas
tables = pd.read_sql("SELECT name FROM sqlite_master WHERE type='table';", conn)
print("=== TABLAS EN LA BASE ===")
print(tables)

# Mostrar primeras filas de la tabla principal
df = pd.read_sql("SELECT * FROM transactions_clean LIMIT 10;", conn)
print("\n=== PRIMERAS FILAS ===")
print(df)

conn.close()
