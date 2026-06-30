"""Teste simples para conferir se os arquivos principais importam sem erro."""

import artista
import atracao
import evento
import genero_musical
import organizador


def conferir_funcoes(modulo):
    for nome in ["cadastrar", "listar", "alterar", "excluir"]:
        assert hasattr(modulo, nome), f"Função {nome} não encontrada em {modulo.__name__}"


if __name__ == "__main__":
    for modulo in [organizador, evento, atracao, artista, genero_musical]:
        conferir_funcoes(modulo)
    print("Teste básico concluído: módulos e funções principais encontrados.")
