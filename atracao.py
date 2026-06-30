from conexao import conectar
from util import ler_inteiro, ler_texto, pausar


def cadastrar():
    print("\n--- Cadastrar Atração ---")
    id_evento = ler_inteiro("ID do evento: ")
    id_artista = ler_inteiro("ID do artista: ")
    duracao = ler_inteiro("Duração em minutos: ")
    data = ler_texto("Data da atração (AAAA-MM-DD): ")
    hora = ler_texto("Hora da atração (HH:MM:SS): ")

    try:
        conexao = conectar()
        if conexao is None:
            return
        cursor = conexao.cursor()
        sql = """
            INSERT INTO tb_atracao (id_evento, id_artista, duracao, data, hora)
            VALUES (%s, %s, %s, %s, %s)
        """
        cursor.execute(sql, (id_evento, id_artista, duracao, data, hora))
        conexao.commit()
        print("Atração cadastrada com sucesso!")
    except Exception as erro:
        print(f"Erro ao cadastrar atração: {erro}")
        print("Confira se os IDs de evento e artista existem.")
    finally:
        try:
            cursor.close()
            conexao.close()
        except Exception:
            pass


def listar():
    print("\n--- Lista de Atrações ---")
    try:
        conexao = conectar()
        if conexao is None:
            return
        cursor = conexao.cursor()
        sql = """
            SELECT at.id_atracao, e.nome, ar.nome, at.duracao, at.data, at.hora
            FROM tb_atracao at
            INNER JOIN tb_evento e ON at.id_evento = e.id_evento
            INNER JOIN tb_artista ar ON at.id_artista = ar.id_artista
            ORDER BY at.data, at.hora, at.id_atracao
        """
        cursor.execute(sql)
        registros = cursor.fetchall()
        if not registros:
            print("Nenhuma atração cadastrada.")
        for item in registros:
            print(f"ID: {item[0]} | Evento: {item[1]} | Artista: {item[2]} | Duração: {item[3]} min | Data: {item[4]} | Hora: {item[5]}")
    except Exception as erro:
        print(f"Erro ao listar atrações: {erro}")
    finally:
        try:
            cursor.close()
            conexao.close()
        except Exception:
            pass


def alterar():
    print("\n--- Alterar Atração ---")
    listar()
    id_atracao = ler_inteiro("ID da atração que deseja alterar: ")
    id_evento = ler_inteiro("Novo ID do evento: ")
    id_artista = ler_inteiro("Novo ID do artista: ")
    duracao = ler_inteiro("Nova duração em minutos: ")
    data = ler_texto("Nova data (AAAA-MM-DD): ")
    hora = ler_texto("Nova hora (HH:MM:SS): ")

    try:
        conexao = conectar()
        if conexao is None:
            return
        cursor = conexao.cursor()
        sql = """
            UPDATE tb_atracao
            SET id_evento=%s, id_artista=%s, duracao=%s, data=%s, hora=%s
            WHERE id_atracao=%s
        """
        cursor.execute(sql, (id_evento, id_artista, duracao, data, hora, id_atracao))
        conexao.commit()
        if cursor.rowcount > 0:
            print("Atração alterada com sucesso!")
        else:
            print("Atração não encontrada.")
    except Exception as erro:
        print(f"Erro ao alterar atração: {erro}")
    finally:
        try:
            cursor.close()
            conexao.close()
        except Exception:
            pass


def excluir():
    print("\n--- Excluir Atração ---")
    listar()
    id_atracao = ler_inteiro("ID da atração que deseja excluir: ")

    try:
        conexao = conectar()
        if conexao is None:
            return
        cursor = conexao.cursor()
        cursor.execute("DELETE FROM tb_atracao WHERE id_atracao=%s", (id_atracao,))
        conexao.commit()
        if cursor.rowcount > 0:
            print("Atração excluída com sucesso!")
        else:
            print("Atração não encontrada.")
    except Exception as erro:
        print(f"Erro ao excluir atração: {erro}")
    finally:
        try:
            cursor.close()
            conexao.close()
        except Exception:
            pass


def menu():
    while True:
        print("\n=== Menu Atração ===")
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
