"""Arquivo responsável pela conexão com o banco MySQL do Arraiá Manager."""

import os


DB_CONFIG = {
    "host": os.getenv("ARRAIA_DB_HOST", "localhost"),
    "user": os.getenv("ARRAIA_DB_USER", "root"),
    "password": os.getenv("ARRAIA_DB_PASSWORD", ""),
    "database": "db_ArraiaManager",
}


def conectar():
    """Abre e retorna uma conexão com o banco db_ArraiaManager."""
    try:
        import mysql.connector

        conexao = mysql.connector.connect(**DB_CONFIG)
        return conexao
    except Exception as erro:
        print("Erro ao conectar ao banco de dados MySQL.")
        print("Verifique se o MySQL está ligado, se o banco db_ArraiaManager existe")
        print("e se o mysql-connector-python foi instalado.")
        print(f"Detalhes: {erro}")
        return None


def testar_conexao():
    """Testa rapidamente se a conexão pode ser aberta."""
    conexao = conectar()
    if conexao is not None:
        print("Conexão realizada com sucesso!")
        conexao.close()
        return True
    return False
