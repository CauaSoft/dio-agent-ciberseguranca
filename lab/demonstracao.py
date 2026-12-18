# Roda os mesmos testes nas duas versões do login e mostra o resultado.
# Funciona de qualquer pasta: python lab/demonstracao.py
import importlib.util
from pathlib import Path

PASTA = Path(__file__).resolve().parent


def carregar(nome_arquivo):
    caminho = PASTA / nome_arquivo
    spec = importlib.util.spec_from_file_location(caminho.stem, caminho)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


versoes = [
    ("Vulnerável", carregar("app_vulneravel.py").login),
    ("Corrigido", carregar("app.py").login),
]

testes = [
    ("Login certo (ana)", "ana", "senha123"),
    ("Senha errada", "ana", "errada"),
    ("Ataque de laboratório", "' OR '1'='1' --", "qualquer"),
]

print(f"{'Teste':<24}{'Versão':<12}Resultado")
print("-" * 52)
for nome_teste, usuario, senha in testes:
    for nome_versao, login in versoes:
        resultado = "ACEITO" if login(usuario, senha) else "recusado"
        print(f"{nome_teste:<24}{nome_versao:<12}{resultado}")
