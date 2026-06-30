"""Funções simples de apoio para entrada de dados no terminal."""


def ler_inteiro(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Digite um número inteiro válido.")


def ler_texto(mensagem, obrigatorio=True):
    while True:
        valor = input(mensagem).strip()
        if valor or not obrigatorio:
            return valor if valor else None
        print("Este campo é obrigatório.")


def pausar():
    input("\nPressione ENTER para continuar...")
