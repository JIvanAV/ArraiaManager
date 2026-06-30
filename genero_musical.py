from conexao import conectar
from util import ler_inteiro, ler_texto, pausar


def cadastrar():
    print("\n--- Cadastrar Gênero Musical ---")
    descricao = ler_texto("Descrição do gênero: ")

    try:
        conexao = conectar()
        if conexao is None:
            return
        cursor = conexao.cursor()
        cursor.execute("INSERT INTO tb_genero_musical (descricao) VALUES (%s)", (descricao,))
        conexao.commit()
        print("Gênero musical cadastrado com sucesso!")
    except Exception as erro:
        print(f"Erro ao cadastrar gênero musical: {erro}")
    finally:
        try:
            cursor.close()
            conexao.close()
        except Exception:
            pass


def listar():
    print("\n--- Lista de Gêneros Musicais ---")
    try:
        conexao = conectar()
        if conexao is None:
            return
        cursor = conexao.cursor()
        cursor.execute("SELECT id_genero, descricao FROM tb_genero_musical ORDER BY id_genero")
        registros = cursor.fetchall()
        if not registros:
            print("Nenhum gênero musical cadastrado.")
        for item in registros:
            print(f"ID: {item[0]} | Descrição: {item[1]}")
    except Exception as erro:
        print(f"Erro ao listar gêneros musicais: {erro}")
    finally:
        try:
            cursor.close()
            conexao.close()
        except Exception:
            pass


def alterar():
    print("\n--- Alterar Gênero Musical ---")
    listar()
    id_genero = ler_inteiro("ID do gênero que deseja alterar: ")
    descricao = ler_texto("Nova descrição: ")

    try:
        conexao = conectar()
        if conexao is None:
            return
        cursor = conexao.cursor()
        cursor.execute("UPDATE tb_genero_musical SET descricao=%s WHERE id_genero=%s", (descricao, id_genero))
        conexao.commit()
        if cursor.rowcount > 0:
            print("Gênero musical alterado com sucesso!")
        else:
            print("Gênero musical não encontrado.")
    except Exception as erro:
        print(f"Erro ao alterar gênero musical: {erro}")
    finally:
        try:
            cursor.close()
            conexao.close()
        except Exception:
            pass


def excluir():
    print("\n--- Excluir Gênero Musical ---")
    listar()
    id_genero = ler_inteiro("ID do gênero que deseja excluir: ")

    try:
        conexao = conectar()
        if conexao is None:
            return
        cursor = conexao.cursor()
        cursor.execute("DELETE FROM tb_genero_musical WHERE id_genero=%s", (id_genero,))
        conexao.commit()
        if cursor.rowcount > 0:
            print("Gênero musical excluído com sucesso!")
        else:
            print("Gênero musical não encontrado.")
    except Exception as erro:
        print(f"Erro ao excluir gênero musical: {erro}")
        print("Verifique se existe algum artista ligado a este gênero.")
    finally:
        try:
            cursor.close()
            conexao.close()
        except Exception:
            pass


def menu():
    while True:
        print("\n=== Menu Gênero Musical ===")
        print("1 - Cadastrar")
        print("2 - Listar")
        print("3 - Alterar")
        print("4 - Excluir")
        print("0 - Voltar")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar()
            pausar()
        elif opcao == "2":
            listar()
            pausar()
        elif opcao == "3":
            alterar()
            pausar()
        elif opcao == "4":
            excluir()
            pausar()
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")
