import pandas as pd
import numpy as np

# ========================
# 1. Cargar el dataset
# ========================
df = pd.read_csv("etl_transactions_5000.csv")

# ========================
# 2. Normalización de columnas
# ========================

# Convertir timestamp a datetime
df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")

# Normalizar strings (lowercase y strip)
string_cols = ["currency", "merchant", "category", "status", "channel", "card_type"]
for col in string_cols:
    df[col] = df[col].astype(str).str.strip().str.lower()

# ========================
# 3. Crear columna is_refund
# ========================
df["is_refund"] = df["amount"] < 0

# ========================
# 4. Detectar outliers con IQR
# ========================
Q1 = df["amount"].quantile(0.25)
Q3 = df["amount"].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

df["is_outlier"] = (df["amount"] < lower_bound) | (df["amount"] > upper_bound)

# ========================
# 5. Flag de riesgo (regla simple)
# ========================
df["is_risky"] = (
    (df["status"] == "declined") |
    (df["is_outlier"]) |
    (df["is_refund"])
)

# ========================
# 6. Otras columnas derivadas útiles
# ========================

# Día, mes y año
df["year"] = df["timestamp"].dt.year
df["month"] = df["timestamp"].dt.month
df["day"] = df["timestamp"].dt.day

# Día de la semana
df["weekday"] = df["timestamp"].dt.day_name()

# Franja horaria
df["hour"] = df["timestamp"].dt.hour

# ========================
# 7. Exportar dataset procesado
# ========================
df.to_csv("processed_transactions.csv", index=False)

print("Transformación completada. Archivo generado: processed_transactions.csv")
