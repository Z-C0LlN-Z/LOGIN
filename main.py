import streamlit as st
import sqlite3
import hashlib
import os
import re
from datetime import datetime

st.set_page_config(
    page_title="ENTRETEIMENT",
    page_icon="🔐",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=Lato:wght@300;400;700&display=swap');

*, html, body, [class*="css"] {
    font-family: 'Lato', sans-serif;
}

/* Fondo general */
.stApp {
    background: #0a0a0f;
    min-height: 100vh;
}

/* Ocultar decoraciones de streamlit */
#MainMenu, footer, header { visibility: hidden; }

/* Título principal */
.auth-title {
    font-family: 'Syne', sans-serif;
    font-size: 3rem;
    font-weight: 800;
    color: #ffffff;
    letter-spacing: -2px;
    line-height: 1;
    text-align: center;
    margin-bottom: 0.2rem;
}
.auth-title span { color: #00e5a0; }

.auth-sub {
    text-align: center;
    color: #555566;
    font-size: 0.9rem;
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-bottom: 2.5rem;
}

/* Card del formulario */
.form-card {
    background: #13131d;
    border: 1px solid #1e1e2e;
    border-radius: 20px;
    padding: 2.5rem 2.5rem 2rem;
    box-shadow: 0 0 60px rgba(0,229,160,0.04), 0 20px 40px rgba(0,0,0,0.4);
    max-width: 440px;
    margin: 0 auto;
}

/* Inputs */
.stTextInput > label {
    color: #888899 !important;
    font-size: 0.78rem !important;
    letter-spacing: 1.5px !important;
    text-transform: uppercase !important;
    font-family: 'Lato', sans-serif !important;
}
.stTextInput > div > div > input {
    background: #0d0d16 !important;
    border: 1px solid #1e1e2e !important;
    border-radius: 10px !important;
    color: #e8e8f0 !important;
    font-family: 'Lato', sans-serif !important;
    font-size: 1rem !important;
    padding: 0.7rem 1rem !important;
    transition: border-color 0.2s ease !important;
}
.stTextInput > div > div > input:focus {
    border-color: #00e5a0 !important;
    box-shadow: 0 0 0 2px rgba(0,229,160,0.12) !important;
}

/* Botón primario */
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #00e5a0, #00b87a) !important;
    color: #0a0a0f !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 1rem !important;
    letter-spacing: 0.5px !important;
    padding: 0.65rem 2rem !important;
    width: 100% !important;
    margin-top: 0.5rem !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 4px 20px rgba(0,229,160,0.25) !important;
}
.stButton > button[kind="primary"]:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 28px rgba(0,229,160,0.35) !important;
}

/* Botón secundario */
.stButton > button[kind="secondary"] {
    background: transparent !important;
    color: #00e5a0 !important;
    border: 1px solid #1e1e2e !important;
    border-radius: 10px !important;
    font-family: 'Lato', sans-serif !important;
    font-weight: 400 !important;
    font-size: 0.88rem !important;
    width: 100% !important;
    transition: all 0.2s ease !important;
}
.stButton > button[kind="secondary"]:hover {
    border-color: #00e5a0 !important;
    background: rgba(0,229,160,0.05) !important;
}

/* Alerts */
.stAlert {
    border-radius: 10px !important;
    border: none !important;
    font-family: 'Lato', sans-serif !important;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: #0d0d16;
    border-radius: 12px;
    padding: 4px;
    gap: 4px;
    border: 1px solid #1e1e2e;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 8px;
    color: #555566 !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.9rem !important;
    letter-spacing: 0.5px;
    transition: all 0.2s !important;
}
.stTabs [aria-selected="true"] {
    background: #1e1e2e !important;
    color: #00e5a0 !important;
}
.stTabs [data-baseweb="tab-border"] { display: none !important; }

/* Dashboard */
.dash-header {
    background: linear-gradient(135deg, #13131d, #1a1a2e);
    border: 1px solid #1e1e2e;
    border-radius: 16px;
    padding: 2rem;
    margin-bottom: 1.5rem;
    position: relative;
    overflow: hidden;
}
.dash-header::before {
    content: '';
    position: absolute;
    top: -50%;
    right: -10%;
    width: 200px;
    height: 200px;
    background: radial-gradient(circle, rgba(0,229,160,0.08) 0%, transparent 70%);
    border-radius: 50%;
}
.dash-welcome {
    font-family: 'Syne', sans-serif;
    font-size: 1.8rem;
    font-weight: 800;
    color: #fff;
    letter-spacing: -1px;
}
.dash-welcome span { color: #00e5a0; }
.dash-meta { color: #555566; font-size: 0.85rem; margin-top: 0.3rem; }

.stat-box {
    background: #13131d;
    border: 1px solid #1e1e2e;
    border-radius: 14px;
    padding: 1.2rem 1.5rem;
    text-align: center;
}
.stat-num {
    font-family: 'Syne', sans-serif;
    font-size: 2rem;
    font-weight: 800;
    color: #00e5a0;
}
.stat-lbl {
    color: #555566;
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    margin-top: 2px;
}

.user-row {
    background: #13131d;
    border: 1px solid #1e1e2e;
    border-radius: 10px;
    padding: 0.9rem 1.2rem;
    margin-bottom: 0.5rem;
    display: flex;
    align-items: center;
    gap: 1rem;
}

.divider {
    border: none;
    border-top: 1px solid #1e1e2e;
    margin: 1.5rem 0;
}

.tag-admin {
    background: rgba(0,229,160,0.1);
    color: #00e5a0;
    border: 1px solid rgba(0,229,160,0.3);
    padding: 2px 10px;
    border-radius: 20px;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
}
.tag-user {
    background: rgba(100,100,180,0.1);
    color: #8888cc;
    border: 1px solid rgba(100,100,180,0.2);
    padding: 2px 10px;
    border-radius: 20px;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
}
</style>
""", unsafe_allow_html=True)

DB_PATH = "authflow.db"

def get_conn():
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def init_db():
    conn = get_conn()
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            username  TEXT    UNIQUE NOT NULL,
            email     TEXT    UNIQUE NOT NULL,
            password  TEXT    NOT NULL,
            nombre    TEXT    NOT NULL,
            rol       TEXT    DEFAULT 'usuario',
            creado_en TEXT    NOT NULL
        )
    """)
    # Admin por defecto
    admin_pw = hash_password("admin123")
    c.execute("""
        INSERT OR IGNORE INTO usuarios (username, email, password, nombre, rol, creado_en)
        VALUES (?, ?, ?, ?, ?, ?)
    """, ("admin", "admin@authflow.com", admin_pw, "Administrador", "admin", datetime.now().strftime("%Y-%m-%d %H:%M")))
    conn.commit()
    conn.close()

def hash_password(pw: str) -> str:
    return hashlib.sha256(pw.encode()).hexdigest()

def registrar_usuario(username, email, password, nombre):
    conn = get_conn()
    c = conn.cursor()
    try:
        c.execute(
            "INSERT INTO usuarios (username, email, password, nombre, rol, creado_en) VALUES (?,?,?,?,?,?)",
            (username.strip(), email.strip().lower(), hash_password(password), nombre.strip(), "usuario", datetime.now().strftime("%Y-%m-%d %H:%M"))
        )
        conn.commit()
        return True, "ok"
    except sqlite3.IntegrityError as e:
        if "username" in str(e):
            return False, "El nombre de usuario ya existe."
        return False, "El email ya está registrado."
    finally:
        conn.close()

def login_usuario(username_or_email, password):
    conn = get_conn()
    c = conn.cursor()
    c.execute(
        "SELECT id, username, email, nombre, rol, creado_en FROM usuarios WHERE (username=? OR email=?) AND password=?",
        (username_or_email, username_or_email, hash_password(password))
    )
    row = c.fetchone()
    conn.close()
    if row:
        return {"id": row[0], "username": row[1], "email": row[2], "nombre": row[3], "rol": row[4], "creado_en": row[5]}
    return None

def listar_usuarios():
    conn = get_conn()
    c = conn.cursor()
    c.execute("SELECT id, username, email, nombre, rol, creado_en FROM usuarios ORDER BY id DESC")
    rows = c.fetchall()
    conn.close()
    return rows

def eliminar_usuario(uid):
    conn = get_conn()
    c = conn.cursor()
    c.execute("DELETE FROM usuarios WHERE id=?", (uid,))
    conn.commit()
    conn.close()

def cambiar_rol(uid, nuevo_rol):
    conn = get_conn()
    c = conn.cursor()
    c.execute("UPDATE usuarios SET rol=? WHERE id=?", (nuevo_rol, uid))
    conn.commit()
    conn.close()

def total_usuarios():
    conn = get_conn()
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM usuarios")
    n = c.fetchone()[0]
    conn.close()
    return n

init_db()

if "user" not in st.session_state:
    st.session_state.user = None

def validar_email(email):
    return re.match(r"^[\w\.-]+@[\w\.-]+\.\w{2,}$", email)

def validar_password(pw):
    return len(pw) >= 6

def pantalla_auth():
    st.markdown('<div class="auth-title">Auth<span>Flow</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="auth-sub">Sistema de autenticación</div>', unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["  Iniciar sesión  ", "  Crear cuenta  "])

    with tab1:
        st.markdown("")
        usuario_input = st.text_input("Usuario o email", placeholder="admin o tu@email.com", key="li_user")
        password_input = st.text_input("Contraseña", type="password", placeholder="••••••••", key="li_pw")

        st.markdown("")
        if st.button("Entrar →", type="primary", key="btn_login"):
            if not usuario_input or not password_input:
                st.error("Completa todos los campos.")
            else:
                user = login_usuario(usuario_input.strip(), password_input)
                if user:
                    st.session_state.user = user
                    st.success(f"¡Bienvenido, {user['nombre']}!")
                    st.rerun()
                else:
                    st.error("Credenciales incorrectas. Verifica usuario y contraseña.")

        st.markdown('<hr class="divider">', unsafe_allow_html=True)
        st.caption("🔑 Cuenta demo: usuario `admin` · contraseña `admin123`")

    with tab2:
        st.markdown("")
        reg_nombre   = st.text_input("Nombre completo", placeholder="Juan Pérez", key="rg_nombre")
        reg_user     = st.text_input("Nombre de usuario", placeholder="juanperez", key="rg_user")
        reg_email    = st.text_input("Email", placeholder="juan@correo.com", key="rg_email")
        reg_pw       = st.text_input("Contraseña", type="password", placeholder="Mín. 6 caracteres", key="rg_pw")
        reg_pw2      = st.text_input("Confirmar contraseña", type="password", placeholder="Repite la contraseña", key="rg_pw2")

        st.markdown("")
        if st.button("Crear cuenta →", type="primary", key="btn_registro"):
            errores = []
            if not all([reg_nombre, reg_user, reg_email, reg_pw, reg_pw2]):
                errores.append("Todos los campos son obligatorios.")
            if reg_pw != reg_pw2:
                errores.append("Las contraseñas no coinciden.")
            if not validar_password(reg_pw):
                errores.append("La contraseña debe tener al menos 6 caracteres.")
            if not validar_email(reg_email):
                errores.append("El email no tiene un formato válido.")
            if " " in reg_user:
                errores.append("El usuario no puede contener espacios.")

            if errores:
                for e in errores:
                    st.error(e)
            else:
                ok, msg = registrar_usuario(reg_user, reg_email, reg_pw, reg_nombre)
                if ok:
                    st.success("✅ Cuenta creada. Ya puedes iniciar sesión.")
                    st.balloons()
                else:
                    st.error(msg)

def pantalla_dashboard():
    user = st.session_state.user
    total = total_usuarios()
    ahora = datetime.now().strftime("%d %b %Y, %H:%M")

    # Header
    st.markdown(f"""
    <div class="dash-header">
        <div class="dash-welcome">Hola, <span>{user['nombre'].split()[0]}</span> 👋</div>
        <div class="dash-meta">📅 {ahora} &nbsp;·&nbsp; 🎭 {user['rol'].capitalize()} &nbsp;·&nbsp; @{user['username']}</div>
    </div>
    """, unsafe_allow_html=True)

    # Estadísticas
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f'<div class="stat-box"><div class="stat-num">{total}</div><div class="stat-lbl">Usuarios totales</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="stat-box"><div class="stat-num">{user["id"]}</div><div class="stat-lbl">Tu ID</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div class="stat-box"><div class="stat-num">✓</div><div class="stat-lbl">Sesión activa</div></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Mi perfil
    with st.expander("👤 Mi perfil", expanded=True):
        c1, c2 = st.columns(2)
        c1.text_input("Nombre completo", value=user["nombre"], disabled=True)
        c2.text_input("Usuario", value=user["username"], disabled=True)
        c1.text_input("Email", value=user["email"], disabled=True)
        c2.text_input("Miembro desde", value=user["creado_en"], disabled=True)

    # Panel admin
    if user["rol"] == "admin":
        st.markdown("---")
        st.markdown("### 🛡️ Panel de administración")

        usuarios = listar_usuarios()
        for row in usuarios:
            uid, uname, uemail, unombre, urol, ucreado = row
            es_yo = uid == user["id"]

            col1, col2, col3, col4 = st.columns([3, 2, 2, 1])
            col1.markdown(f"**{unombre}** &nbsp; `@{uname}`  \n<span style='color:#555566;font-size:0.8rem'>{uemail}</span>", unsafe_allow_html=True)
            col2.markdown(f"<span class='tag-{'admin' if urol=='admin' else 'user'}'>{urol}</span>", unsafe_allow_html=True)
            col3.markdown(f"<span style='color:#444455;font-size:0.8rem'>{ucreado}</span>", unsafe_allow_html=True)

            if not es_yo:
                with col4:
                    if st.button("🗑️", key=f"del_{uid}", help="Eliminar usuario"):
                        eliminar_usuario(uid)
                        st.rerun()
            else:
                col4.markdown("<span style='color:#333344;font-size:0.8rem'>Tú</span>", unsafe_allow_html=True)

            st.markdown('<hr style="border-color:#1e1e2e;margin:0.4rem 0">', unsafe_allow_html=True)

    # Cerrar sesión
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("Cerrar sesión", type="secondary"):
        st.session_state.user = None
        st.rerun()

if st.session_state.user:
    pantalla_dashboard()
else:
    pantalla_auth()