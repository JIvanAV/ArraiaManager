from conexao import conectar
from util import ler_inteiro, ler_texto, pausar


def cadastrar():
    print("\n--- Cadastrar Artista ---")
    id_genero = ler_inteiro("ID do gênero musical: ")
    nome = ler_texto("Nome do artista: ")
    biografia = ler_texto("Biografia: ", obrigatorio=False)
    site = ler_texto("Site: ", obrigatorio=False)
    instagram = ler_texto("Instagram: ", obrigatorio=False)

    try:
        # Pega a conexão lá do módulo de conexão
        conexao = conectar()
        if conexao is None:
            return
        cursor = conexao.cursor()
        # SQL básico pra inserir artista, espero que o ID seja autoincrement
        sql = """
            INSERT INTO tb_artista (id_genero, nome, biografia, site, instagram)
            VALUES (%s, %s, %s, %s, %s)
        """
        # Executa e commita pro banco
        cursor.execute(sql, (id_genero, nome, biografia, site, instagram))
        conexao.commit()
        print("Artista cadastrado com sucesso!")
    except Exception as erro:
        # Se der erro aqui, provavelmente o ID do gênero tá errado
        print(f"Erro ao cadastrar artista: {erro}")
        print("Confira se o ID do gênero musical existe.")
    finally:
        try:
            cursor.close()
            conexao.close()
        except Exception:
            pass


def listar():
    print("\n--- Lista de Artistas ---")
    try:
        conexao = conectar()
        if conexao is None:
            return
        cursor = conexao.cursor()
        sql = """
            SELECT a.id_artista, a.nome, g.descricao, a.biografia, a.site, a.instagram
            FROM tb_artista a
            INNER JOIN tb_genero_musical g ON a.id_genero = g.id_genero
            ORDER BY a.id_artista
        """
        cursor.execute(sql)
        registros = cursor.fetchall()
        if not registros:
            print("Nenhum artista cadastrado.")
        for item in registros:
            print(f"ID: {item[0]} | Nome: {item[1]} | Gênero: {item[2]} | Site: {item[4]} | Instagram: {item[5]}")
            if item[3]:
                print(f"  Biografia: {item[3]}")
    except Exception as erro:
        print(f"Erro ao listar artistas: {erro}")
    finally:
        try:
            cursor.close()
            conexao.close()
        except Exception:
            pass


def alterar():
    print("\n--- Alterar Artista ---")
    listar()
    id_artista = ler_inteiro("ID do artista que deseja alterar: ")
    id_genero = ler_inteiro("Novo ID do gênero musical: ")
    nome = ler_texto("Novo nome: ")
    biografia = ler_texto("Nova biografia: ", obrigatorio=False)
    site = ler_texto("Novo site: ", obrigatorio=False)
    instagram = ler_texto("Novo Instagram: ", obrigatorio=False)

    try:
        conexao = conectar()
        if conexao is None:
            return
        cursor = conexao.cursor()
        sql = """
            UPDATE tb_artista
            SET id_genero=%s, nome=%s, biografia=%s, site=%s, instagram=%s
            WHERE id_artista=%s
        """
        cursor.execute(sql, (id_genero, nome, biografia, site, instagram, id_artista))
        conexao.commit()
        if cursor.rowcount > 0:
            print("Artista alterado com sucesso!")
        else:
            print("Artista não encontrado.")
    except Exception as erro:
        print(f"Erro ao alterar artista: {erro}")
    finally:
        try:
            cursor.close()
            conexao.close()
        except Exception:
            pass


def excluir():
    print("\n--- Excluir Artista ---")
    listar()
    id_artista = ler_inteiro("ID do artista que deseja excluir: ")

    try:
        conexao = conectar()
        if conexao is None:
            return
        cursor = conexao.cursor()
        cursor.execute("DELETE FROM tb_artista WHERE id_artista=%s", (id_artista,))
        conexao.commit()
        if cursor.rowcount > 0:
            print("Artista excluído com sucesso!")
        else:
            print("Artista não encontrado.")
    except Exception as erro:
        print(f"Erro ao excluir artista: {erro}")
        print("Verifique se existe alguma atração ligada a este artista.")
    finally:
        try:
            cursor.close()
            conexao.close()
        except Exception:
            pass


def menu():
    while True:
        print("\n=== Menu Artista ===")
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
