# ============================================================
# Sistema: Simulador Imobiliário Inteligente
# Arquivo: src/banco.py
# Descrição: Persistência com SQLite
# Versão: 1.0
# Autora: Vanusagomes-dev
# ============================================================

import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DB_DIR = BASE_DIR / "data"
DB_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH = DB_DIR / "simulador.db"


def conectar():
    """Retorna a conexão com o banco SQLite."""
    return sqlite3.connect(DB_PATH)


def coluna_existe(cursor, tabela, coluna):
    """Verifica se uma coluna já existe."""
    cursor.execute(f"PRAGMA table_info({tabela})")
    return coluna in {
        linha[1]
        for linha in cursor.fetchall()
    }


def adicionar_coluna(cursor, tabela, coluna, tipo):
    """Adiciona uma coluna apenas se ela ainda não existir."""
    if not coluna_existe(cursor, tabela, coluna):
        cursor.execute(
            f"ALTER TABLE {tabela} ADD COLUMN {coluna} {tipo}"
        )


def criar_tabelas():
    """Cria as tabelas e aplica pequenas migrações compatíveis."""

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            data_nascimento TEXT,
            renda REAL,
            renda_per_capita REAL,
            quantidade_pessoas INTEGER,
            telefone TEXT,
            email TEXT,
            estado_civil TEXT,
            cpf TEXT,
            possui_fgts INTEGER DEFAULT 0,
            cidade TEXT DEFAULT 'São Paulo',
            estado TEXT DEFAULT 'SP',
            observacoes TEXT,
            data_cadastro TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS simulacoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER,
            data_simulacao TEXT,
            data_nascimento TEXT,
            renda REAL,
            renda_per_capita REAL,
            quantidade_pessoas INTEGER,
            valor_imovel REAL,
            valor_entrada REAL,
            possui_fgts INTEGER DEFAULT 0,
            prazo_obra_meses INTEGER,
            prazo_meses INTEGER,
            modalidade TEXT,
            valor_financiamento REAL,
            valor_parcela REAL,
            taxa_juros REAL,
            subsidio_estimado REAL,
            cidade TEXT DEFAULT 'São Paulo',
            estado TEXT DEFAULT 'SP',
            observacoes TEXT,
            FOREIGN KEY (cliente_id)
                REFERENCES clientes (id)
        )
    """)

    # Compatibilidade com banco já criado anteriormente.
    adicionar_coluna(cursor, "clientes", "data_cadastro", "TEXT")
    adicionar_coluna(cursor, "clientes", "renda_per_capita", "REAL")
    adicionar_coluna(cursor, "clientes", "quantidade_pessoas", "INTEGER")
    adicionar_coluna(cursor, "clientes", "possui_fgts", "INTEGER DEFAULT 0")
    adicionar_coluna(cursor, "clientes", "cidade", "TEXT DEFAULT 'São Paulo'")
    adicionar_coluna(cursor, "clientes", "estado", "TEXT DEFAULT 'SP'")

    adicionar_coluna(cursor, "simulacoes", "renda_per_capita", "REAL")
    adicionar_coluna(cursor, "simulacoes", "taxa_juros", "REAL")
    adicionar_coluna(cursor, "simulacoes", "cidade", "TEXT DEFAULT 'São Paulo'")
    adicionar_coluna(cursor, "simulacoes", "estado", "TEXT DEFAULT 'SP'")

    conn.commit()
    conn.close()


def inserir_cliente(
    nome,
    data_nascimento,
    renda,
    telefone,
    email,
    estado_civil,
    cpf=None,
    observacoes=None,
    renda_per_capita=None,
    quantidade_pessoas=None,
    possui_fgts=False,
    cidade="São Paulo",
    estado="SP"
):
    """Insere um cliente e retorna o ID."""

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO clientes (
            nome,
            data_nascimento,
            renda,
            renda_per_capita,
            quantidade_pessoas,
            telefone,
            email,
            estado_civil,
            cpf,
            possui_fgts,
            cidade,
            estado,
            observacoes,
            data_cadastro
        )
        VALUES (
            ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
            datetime('now', 'localtime')
        )
    """, (
        nome,
        data_nascimento,
        renda,
        renda_per_capita,
        quantidade_pessoas,
        telefone,
        email,
        estado_civil,
        cpf,
        1 if possui_fgts else 0,
        cidade,
        estado,
        observacoes
    ))

    cliente_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return cliente_id


def listar_clientes():
    """Retorna todos os clientes cadastrados."""

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            nome,
            data_nascimento,
            renda,
            renda_per_capita,
            quantidade_pessoas,
            telefone,
            email,
            estado_civil,
            cpf,
            possui_fgts,
            cidade,
            estado,
            observacoes,
            data_cadastro
        FROM clientes
        ORDER BY id DESC
    """)

    registros = cursor.fetchall()
    conn.close()

    return registros


def inserir_simulacao(
    cliente_id,
    data_simulacao,
    data_nascimento,
    renda,
    quantidade_pessoas,
    valor_imovel,
    valor_entrada,
    possui_fgts,
    prazo_obra_meses,
    prazo_meses,
    modalidade,
    valor_financiamento,
    valor_parcela,
    subsidio_estimado,
    observacoes=None,
    renda_per_capita=None,
    taxa_juros=None,
    cidade="São Paulo",
    estado="SP"
):
    """Insere uma simulação vinculada ao cliente."""

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO simulacoes (
            cliente_id,
            data_simulacao,
            data_nascimento,
            renda,
            renda_per_capita,
            quantidade_pessoas,
            valor_imovel,
            valor_entrada,
            possui_fgts,
            prazo_obra_meses,
            prazo_meses,
            modalidade,
            valor_financiamento,
            valor_parcela,
            taxa_juros,
            subsidio_estimado,
            cidade,
            estado,
            observacoes
        )
        VALUES (
            ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
            ?, ?, ?, ?, ?, ?, ?, ?
        )
    """, (
        cliente_id,
        data_simulacao,
        data_nascimento,
        renda,
        renda_per_capita,
        quantidade_pessoas,
        valor_imovel,
        valor_entrada,
        1 if possui_fgts else 0,
        prazo_obra_meses,
        prazo_meses,
        modalidade,
        valor_financiamento,
        valor_parcela,
        taxa_juros,
        subsidio_estimado,
        cidade,
        estado,
        observacoes
    ))

    sim_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return sim_id


def listar_simulacoes():
    """Retorna o histórico de simulações com cliente associado."""

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            s.id,
            s.cliente_id,
            c.nome AS cliente,
            s.data_simulacao,
            s.data_nascimento,
            s.renda,
            s.renda_per_capita,
            s.quantidade_pessoas,
            s.valor_imovel,
            s.valor_entrada,
            s.possui_fgts,
            s.prazo_obra_meses,
            s.prazo_meses,
            s.modalidade,
            s.valor_financiamento,
            s.valor_parcela,
            s.taxa_juros,
            s.subsidio_estimado,
            s.cidade,
            s.estado,
            s.observacoes
        FROM simulacoes AS s
        LEFT JOIN clientes AS c
            ON c.id = s.cliente_id
        ORDER BY s.id DESC
    """)

    registros = cursor.fetchall()
    conn.close()

    return registros
