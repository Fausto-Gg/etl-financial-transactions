import pandas as pd
import numpy as np
import sqlite3
from datetime import datetime

# =====================================================
#                ETL PIPELINE COMPLETO
# =====================================================

CSV_PATH = "etl_transactions_5000.csv"
DB_PATH = "transactions.db"
TABLE_NAME = "transactions_clean"

# -----------------------------------------------------
#                EXTRACT
# -----------------------------------------------------

def extract_csv(path):
    print("[EXTRACT] Leyendo CSV...")
    df = pd.read_csv(path)
    print(f"   → {df.shape[0]} filas cargadas.")
    return df

# -----------------------------------------------------
#                TRANSFORM
# -----------------------------------------------------

def transform_data(df):
    print("[TRANSFORM] Iniciando transformaciones...")

    # 1) Normalizar columnas
    df.columns = [c.lower().strip() for c in df.columns]

    # 2) Convertir timestamp → datetime
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")

    # 3) Eliminar filas sin fecha válida
    df = df.dropna(subset=["timestamp"])

    # 4) Normalizar categorías (lowercase)
    df["currency"] = df["currency"].str.upper()
    df["merchant"] = df["merchant"].str.title()
    df["category"] = df["category"].str.title()
    df["status"] = df["status"].str.lower()
    df["channel"] = df["channel"].str.lower()
    df["card_type"] = df["card_type"].str.lower()

    # 5) Crear nuevas columnas
    df["year"] = df["timestamp"].dt.year
    df["month"] = df["timestamp"].dt.month
    df["day"] = df["timestamp"].dt.day

    # 6) Manejar outliers en amount
    q1 = df["amount"].quantile(0.01)
    q99 = df["amount"].quantile(0.99)
    df["amount_clipped"] = df["amount"].clip(lower=q1, upper=q99)

    # 7) Crear columna ABSOLUTA para análisis financiero
    df["amount_abs"] = df["amount"].abs()

    print("   → Transformación completa.")
    return df

# -----------------------------------------------------
#                LOAD  
# -----------------------------------------------------

def load_to_sqlite(df, db_path, table_name):
    print("[LOAD] Guardando en base SQLite...")

    conn = sqlite3.connect(db_path)
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    conn.close()

    print(f"   → Datos cargados en tabla '{table_name}'.")

# -----------------------------------------------------
#                RUN PIPELINE
# -----------------------------------------------------

def run_pipeline():
    print("Iniciando pipeline ETL...")

    df = extract_csv(CSV_PATH)
    df_clean = transform_data(df)
    load_to_sqlite(df_clean, DB_PATH, TABLE_NAME)

    print("Pipeline finalizado correctamente.")

# -----------------------------------------------------
#                MAIN
# -----------------------------------------------------

if __name__ == "__main__":
    run_pipeline()
