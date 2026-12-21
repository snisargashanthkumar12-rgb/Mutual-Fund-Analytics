import sqlite3
from pathlib import Path

db_path = Path("bluestock_mf.db")
output_path = Path("schema.sql")

connection = sqlite3.connect(db_path)
cursor = connection.cursor()

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    AND name NOT LIKE 'sqlite_%'
    ORDER BY name
""")

tables = cursor.fetchall()

with open(output_path, "w", encoding="utf-8") as file:
    file.write("-- Bluestock Mutual Fund Analytics Database Schema\n\n")

    for (table_name,) in tables:
        cursor.execute(f'PRAGMA table_info("{table_name}")')
        columns = cursor.fetchall()

        definitions = []

        for column in columns:
            column_name = column[1]
            column_type = column[2] or "TEXT"
            definitions.append(f'    "{column_name}" {column_type}')

        file.write(
            f'CREATE TABLE IF NOT EXISTS "{table_name}" (\n'
            + ",\n".join(definitions)
            + "\n);\n\n"
        )

connection.close()

print("Schema file created:", output_path)
print("Tables included:", len(tables))