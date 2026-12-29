from pathlib import Path

from app.database import engine

sql = Path("sql/01_seed_data.sql").read_text(encoding="utf-8")

with engine.begin() as connection:
    connection.exec_driver_sql(sql)

print("Test data loaded successfully.")