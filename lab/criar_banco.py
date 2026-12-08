"""Cria um banco SQLite de laboratorio com um usuario de teste."""
import sqlite3
import hashlib

conexao = sqlite3.connect("banco_de_dados.db")
cursor = conexao.cursor()
cursor.execute(
    "CREATE TABLE IF NOT EXISTS usuarios "
    "(id INTEGER PRIMARY KEY, username TEXT, password_hash TEXT)"
)
senha_hash = hashlib.sha256("senha123".encode()).hexdigest()
cursor.execute(
    "INSERT INTO usuarios (username, password_hash) VALUES (?, ?)",
    ("aluno", senha_hash),
)
conexao.commit()
conexao.close()
print("Banco criado: usuario 'aluno', senha 'senha123'")
