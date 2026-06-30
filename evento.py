from conexao import conectar
from util import ler_inteiro, ler_texto, pausar


def cadastrar():
    print("\n--- Cadastrar Evento ---")
    nome = ler_texto("Nome do evento: ")
    data_inicio = ler_texto("Data de início (AAAA-MM-DD): ")
    data_final = ler_texto("Data final (AAAA-MM-DD): ")
    local = ler_texto("Local: ")
    cidade = ler_texto("Cidade: ")
    estado = ler_texto("Estado (UF): ")[:2].upper()
    capacidade_total = ler_inteiro("Capacidade total: ")
    id_organizador = ler_inteiro("ID do organizador: ")

    try:
        conexao = conectar()
        if conexao is None:
            return
        cursor = conexao.cursor()
        sql = """
            INSERT INTO tb_evento
            (nome, data_inicio, data_final, local, cidade, estado, capacidade_total, id_organizador)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        cursor.execute(sql, (nome, data_inicio, data_final, local, cidade, estado, capacidade_total, id_organizador))
        conexao.commit()
        print("Evento cadastrado com sucesso!")
    except Exception as erro:
        print(f"Erro ao cadastrar evento: {erro}")
        print("Confira as datas e se o ID do organizador existe.")
    finally:
        try:
            cursor.close()
            conexao.close()
        except Exception:
            pass


def listar():
    print("\n--- Lista de Eventos ---")
    try:
        conexao = conectar()
        if conexao is None:
            return
        cursor = conexao.cursor()
        sql = """
            SELECT e.id_evento, e.nome, e.data_inicio, e.data_final, e.local,
                   e.cidade, e.estado, e.capacidade_total, o.nome
            FROM tb_evento e
            INNER JOIN tb_organizador o ON e.id_organizador = o.id_organizador
            ORDER BY e.id_evento
        """
        cursor.execute(sql)
        registros = cursor.fetchall()
        if not registros:
            print("Nenhum evento cadastrado.")
        for item in registros:
            print(f"ID: {item[0]} | Nome: {item[1]} | Período: {item[2]} a {item[3]}")
            print(f"  Local: {item[4]} - {item[5]}/{item[6]} | Capacidade: {item[7]} | Organizador: {item[8]}")
    except Exception as erro:
        print(f"Erro ao listar eventos: {erro}")
    finally:
        try:
            cursor.close()
            conexao.close()
        except Exception:
            pass


def alterar():
    print("\n--- Alterar Evento ---")
    listar()
    id_evento = ler_inteiro("ID do evento que deseja alterar: ")
    nome = ler_texto("Novo nome: ")
    data_inicio = ler_texto("Nova data de início (AAAA-MM-DD): ")
    data_final = ler_texto("Nova data final (AAAA-MM-DD): ")
    local = ler_texto("Novo local: ")
    cidade = ler_texto("Nova cidade: ")
    estado = ler_texto("Novo estado (UF): ")[:2].upper()
    capacidade_total = ler_inteiro("Nova capacidade total: ")
    id_organizador = ler_inteiro("Novo ID do organizador: ")

    try:
        conexao = conectar()
        if conexao is None:
            return
        cursor = conexao.cursor()
        sql = """
            UPDATE tb_evento
            SET nome=%s, data_inicio=%s, data_final=%s, local=%s, cidade=%s,
                estado=%s, capacidade_total=%s, id_organizador=%s
            WHERE id_evento=%s
        """
        valores = (nome, data_inicio, data_final, local, cidade, estado, capacidade_total, id_organizador, id_evento)
        cursor.execute(sql, valores)
        conexao.commit()
        if cursor.rowcount > 0:
            print("Evento alterado com sucesso!")
        else:
            print("Evento não encontrado.")
    except Exception as erro:
        print(f"Erro ao alterar evento: {erro}")
    finally:
        try:
            cursor.close()
            conexao.close()
        except Exception:
            pass


def excluir():
    print("\n--- Excluir Evento ---")
    listar()
    id_evento = ler_inteiro("ID do evento que deseja excluir: ")

    try:
        conexao = conectar()
        if conexao is None:
            return
        cursor = conexao.cursor()
        cursor.execute("DELETE FROM tb_evento WHERE id_evento=%s", (id_evento,))
        conexao.commit()
        if cursor.rowcount > 0:
            print("Evento excluído com sucesso!")
        else:
            print("Evento não encontrado.")
    except Exception as erro:
        print(f"Erro ao excluir evento: {erro}")
        print("Verifique se existe alguma atração ligada a este evento.")
    finally:
        try:
            cursor.close()
            conexao.close()
        except Exception:
            pass


def menu():
    while True:
        print("\n=== Menu Evento ===")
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
