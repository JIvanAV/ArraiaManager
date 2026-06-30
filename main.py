"""
Arraiá Manager - Sistema Integrado de Gestão de Eventos Juninos

Integrantes do grupo:
- Nome do integrante 1:
- Nome do integrante 2:
- Nome do integrante 3:
- Nome do integrante 4:
- Nome do integrante 5:
"""

import artista
import atracao
import evento
import genero_musical
import organizador
from conexao import testar_conexao
from util import pausar


def mostrar_menu_principal():
    print("\n==============================================")
    print("      ARRAIÁ MANAGER - MENU PRINCIPAL")
    print("==============================================")
    print("1 - Organizador")
    print("2 - Evento")
    print("3 - Atração")
    print("4 - Artista")
    print("5 - Gênero Musical")
    print("6 - Testar conexão com o banco")
    print("0 - Sair")


def main():
    while True:
        mostrar_menu_principal()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            organizador.menu()
        elif opcao == "2":
            evento.menu()
        elif opcao == "3":
            atracao.menu()
        elif opcao == "4":
            artista.menu()
        elif opcao == "5":
            genero_musical.menu()
        elif opcao == "6":
            testar_conexao()
            pausar()
        elif opcao == "0":
            print("Sistema encerrado. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
