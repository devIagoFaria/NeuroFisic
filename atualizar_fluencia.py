import sqlite3
from pathlib import Path

caminho = Path(__file__).resolve().parent / "instance" / "neuropsico.db"

if not caminho.is_file():
    raise FileNotFoundError(caminho)

conn = sqlite3.connect(caminho)

try:
    cursor = conn.cursor()

    cursor.execute("PRAGMA table_info(fluencia_verbal)")

    colunas = [
        coluna[1]
        for coluna in cursor.fetchall()
    ]

    novos_campos = {
        "tipo": "VARCHAR(30)",
        "categoria": "VARCHAR(100)",
        "intrusoes": "INTEGER",
        "observacao": "TEXT"
    }

    for campo, tipo in novos_campos.items():

        if campo not in colunas:

            cursor.execute(
                f"ALTER TABLE fluencia_verbal "
                f"ADD COLUMN {campo} {tipo}"
            )

            print(f"Campo {campo} criado.")

        else:
            print(f"Campo {campo} já existe.")

    conn.commit()

    print("Banco atualizado com sucesso!")

finally:
    conn.close()