import pandas as pd
import sqlite3

# ========================
# 1. Cargar dataset procesado
# ========================
df = pd.read_csv("processed_transactions.csv")

# ========================
# 2. Crear conexión a SQLite
# ========================
db_name = "transactions.db"
conn = sqlite3.connect(db_name)
cursor = conn.cursor()

# ========================
# 3. Crear tabla en SQLite
# ========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions (
    transaction_id      INTEGER PRIMARY KEY,
    client_id           INTEGER,
    amount              REAL,
    currency            TEXT,
    timestamp           TEXT,
    merchant            TEXT,
    category            TEXT,
    status              TEXT,
    channel             TEXT,
    card_type           TEXT,
    is_refund           INTEGER,
    is_outlier          INTEGER,
    is_risky            INTEGER,
    year                INTEGER,
    month               INTEGER,
    day                 INTEGER,
    weekday             TEXT,
    hour                INTEGER
);
""")

conn.commit()

# ========================
# 4. Insertar registros
# ========================
df.to_sql("transactions", conn, if_exists="append", index=False)

# ========================
# 5. Validación
# ========================
count = cursor.execute("SELECT COUNT(*) FROM transactions;").fetchone()[0]
print(f"✔️ Carga completada. Registros insertados en SQLite: {count}")

# ========================
# 6. Cerrar conexión
# ========================
conn.close()
print(f"Base de datos creada: {db_name}")
