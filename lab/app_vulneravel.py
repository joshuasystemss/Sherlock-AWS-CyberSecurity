"""
SOMENTE PARA LABORATORIO E ESTUDO.
Login propositalmente vulneravel a SQL Injection (CWE-89).
Nao use este codigo em nenhum sistema real.
"""
import sqlite3
import hashlib


def fazer_login(usuario, senha):
    conexao = sqlite3.connect("banco_de_dados.db")
    cursor = conexao.cursor()

    senha_hash = hashlib.sha256(senha.encode()).hexdigest()

    # FALHA: o texto digitado e juntado direto ao SQL
    query = (
        "SELECT * FROM usuarios WHERE username = '" + usuario +
        "' AND password_hash = '" + senha_hash + "'"
    )
    cursor.execute(query)
    resultado = cursor.fetchone()
    conexao.close()

    return "Acesso Permitido" if resultado else "Acesso Negado."
