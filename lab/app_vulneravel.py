# CÓDIGO VULNERÁVEL DE PROPÓSITO, só para estudo em laboratório.
# Não use este código em nenhum sistema real.
import sqlite3

# Banco em memória com dados INVENTADOS. Guardar senha em texto puro
# também é uma falha, deixada de propósito para estudo.
conexao = sqlite3.connect(":memory:")
conexao.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
conexao.execute("INSERT INTO usuarios VALUES ('ana', 'senha123')")
conexao.execute("INSERT INTO usuarios VALUES ('bruno', 'qwerty')")
conexao.commit()


def login(usuario, senha):
    # FALHA: o SQL é montado juntando o texto digitado (SQL Injection).
    consulta = f"SELECT * FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
    try:
        return conexao.execute(consulta).fetchone() is not None
    except sqlite3.Error:
        return False


if __name__ == "__main__":
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    if login(usuario, senha):
        print("Login OK")
    else:
        print("Usuário ou senha inválidos")
