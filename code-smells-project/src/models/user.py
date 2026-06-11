from ..config.database import get_db

def get_todos_usuarios():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT id, nome, email, tipo, criado_em FROM usuarios")
    rows = cursor.fetchall()
    return [dict(row) for row in rows]

def get_usuario_por_id(id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT id, nome, email, tipo, criado_em FROM usuarios WHERE id = ?", (id,))
    row = cursor.fetchone()
    return dict(row) if row else None

def login_usuario(email, senha):
    db = get_db()
    cursor = db.cursor()
    # TODO: In a real scenario, use password hashing (bcrypt)
    cursor.execute(
        "SELECT id, nome, email, tipo FROM usuarios WHERE email = ? AND senha = ?",
        (email, senha)
    )
    row = cursor.fetchone()
    return dict(row) if row else None

def criar_usuario(nome, email, senha, tipo="cliente"):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO usuarios (nome, email, senha, tipo) VALUES (?, ?, ?, ?)",
        (nome, email, senha, tipo)
    )
    db.commit()
    return cursor.lastrowid
