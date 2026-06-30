from conexao import conectar
from util import ler_inteiro, ler_texto, pausar


def cadastrar():
    print("\n--- Cadastrar Organizador ---")
    nome = ler_texto("Nome: ")
    cnpj = ler_texto("CNPJ: ")
    telefone = ler_texto("Telefone: ")
    email = ler_texto("E-mail: ")

    try:
        conexao = conectar()
        if conexao is None:
            return
        cursor = conexao.cursor()
        sql = "INSERT INTO tb_organizador (nome, cnpj, telefone, email) VALUES (%s, %s, %s, %s)"
        cursor.execute(sql, (nome, cnpj, telefone, email))
        conexao.commit()
        print("Organizador cadastrado com sucesso!")
    except Exception as erro:
        print(f"Erro ao cadastrar organizador: {erro}")
    finally:
        try:
            cursor.close()
            conexao.close()
        except Exception:
            pass


def listar():
    print("\n--- Lista de Organizadores ---")
    try:
        conexao = conectar()
        if conexao is None:
            return
        cursor = conexao.cursor()
        cursor.execute("SELECT id_organizador, nome, cnpj, telefone, email FROM tb_organizador ORDER BY id_organizador")
        registros = cursor.fetchall()
        if not registros:
            print("Nenhum organizador cadastrado.")
        for item in registros:
            print(f"ID: {item[0]} | Nome: {item[1]} | CNPJ: {item[2]} | Telefone: {item[3]} | E-mail: {item[4]}")
    except Exception as erro:
        print(f"Erro ao listar organizadores: {erro}")
    finally:
        try:
            cursor.close()
            conexao.close()
        except Exception:
            pass


def alterar():
    print("\n--- Alterar Organizador ---")
    listar()
    id_organizador = ler_inteiro("ID do organizador que deseja alterar: ")
    nome = ler_texto("Novo nome: ")
    cnpj = ler_texto("Novo CNPJ: ")
    telefone = ler_texto("Novo telefone: ")
    email = ler_texto("Novo e-mail: ")

    try:
        conexao = conectar()
        if conexao is None:
            return
        cursor = conexao.cursor()
        sql = "UPDATE tb_organizador SET nome=%s, cnpj=%s, telefone=%s, email=%s WHERE id_organizador=%s"
        cursor.execute(sql, (nome, cnpj, telefone, email, id_organizador))
        conexao.commit()
        if cursor.rowcount > 0:
            print("Organizador alterado com sucesso!")
        else:
            print("Organizador não encontrado.")
    except Exception as erro:
        print(f"Erro ao alterar organizador: {erro}")
    finally:
        try:
            cursor.close()
            conexao.close()
        except Exception:
            pass


def excluir():
    print("\n--- Excluir Organizador ---")
    listar()
    id_organizador = ler_inteiro("ID do organizador que deseja excluir: ")

    try:
        conexao = conectar()
        if conexao is None:
            return
        cursor = conexao.cursor()
        cursor.execute("DELETE FROM tb_organizador WHERE id_organizador=%s", (id_organizador,))
        conexao.commit()
        if cursor.rowcount > 0:
            print("Organizador excluído com sucesso!")
        else:
            print("Organizador não encontrado.")
    except Exception as erro:
        print(f"Erro ao excluir organizador: {erro}")
        print("Verifique se existe algum evento ligado a este organizador.")
    finally:
        try:
            cursor.close()
            conexao.close()
        except Exception:
            pass


def menu():
    while True:
        print("\n=== Menu Organizador ===")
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
