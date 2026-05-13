import sqlite3
import os


def criar_banco():
    nome_banco = "estoque.db"

    if not os.path.exists(nome_banco):
        print("banco não encontrado...")
    else:
        print("banco encontrado. Carregando, aguarde...")

    conexao = sqlite3.connect(nome_banco)

    cursor = conexao.cursor()

    cursor.execute(
        """CREATE TABLE IF NOT EXISTS produtos(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                quantidade INTEGER NOT NULL,
                preco REAL NOT NULL
        )"""
    )

    conexao.commit()

    cursor.close()

criar_banco()