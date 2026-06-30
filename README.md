# Arraiá Manager

Sistema acadêmico em Python estruturado para gestão de eventos juninos, integrado ao MySQL e ao banco `db_ArraiaManager`.

## Módulos principais

- `main.py`: menu principal do sistema.
- `conexao.py`: conexão com o banco MySQL.
- `organizador.py`: CRUD de organizadores.
- `evento.py`: CRUD de eventos.
- `atracao.py`: CRUD de atrações.
- `artista.py`: CRUD de artistas.
- `genero_musical.py`: CRUD de gêneros musicais.

## Como executar

1. Importe no MySQL o script `SCRIPT DB_ARRAIA_MANAGER.sql` fornecido pelo professor.
2. Instale a dependência:

```bash
pip install -r requirements.txt
```

3. Se seu MySQL não usa usuário `root` sem senha, configure as variáveis de ambiente:

```bash
set ARRAIA_DB_USER=seu_usuario
set ARRAIA_DB_PASSWORD=sua_senha
```

4. Execute:

```bash
python main.py
```

## Observação

O sistema usa `input` e `print` no terminal, com tratamento de erros por `try/except`, conforme a proposta da disciplina de Programação Estruturada.
