from pathlib import Path
from app.database import engine

sql = Path("sql/02_reset_data.sql").read_text(encoding="utf-8")

with engine.connect() as connection:
    connection.exec_driver_sql(sql)
    connection.commit()

print("Test data restored successfully.")