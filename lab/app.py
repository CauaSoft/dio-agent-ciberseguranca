# Versão CORRIGIDA do login de laboratório (compare com app_vulneravel.py).
import sqlite3

# Banco em memória com dados INVENTADOS.
# Próximo passo (não feito aqui): guardar hash da senha, não o texto puro.
conexao = sqlite3.connect(":memory:")
conexao.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
conexao.execute("INSERT INTO usuarios VALUES ('ana', 'senha123')")
conexao.execute("INSERT INTO usuarios VALUES ('bruno', 'qwerty')")
conexao.commit()


def login(usuario, senha):
    # CORREÇÃO: consulta parametrizada. Os "?" separam o comando SQL dos
    # dados, então o que a pessoa digita nunca vira parte do comando.
    consulta = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    try:
        return conexao.execute(consulta, (usuario, senha)).fetchone() is not None
    except sqlite3.Error:
        return False


if __name__ == "__main__":
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    if login(usuario, senha):
        print("Login OK")
    else:
        print("Usuário ou senha inválidos")
