from flask import Flask, request, jsonify, session, redirect, url_for, render_template_string
import sqlite3
import bcrypt

app = Flask(__name__)
app.secret_key = "clave-secreta" 

def init_db():
    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT UNIQUE NOT NULL,
            contrasena TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route("/registro", methods=["POST"])
def registro():
    data = request.get_json()
    usuario = data.get("usuario")
    contrasena = data.get("contraseña")

    if not usuario or not contrasena:
        return jsonify({"error": "Faltan datos"}), 400

    hashed = bcrypt.hashpw(contrasena.encode("utf-8"), bcrypt.gensalt())

    try:
        conn = sqlite3.connect("usuarios.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO usuarios (usuario, contrasena) VALUES (?, ?)", (usuario, hashed))
        conn.commit()
        conn.close()
        return jsonify({"mensaje": "Usuario registrado con éxito"}), 201
    except sqlite3.IntegrityError:
        return jsonify({"error": "El usuario ya existe"}), 409

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    usuario = data.get("usuario")
    contrasena = data.get("contraseña")

    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()
    cursor.execute("SELECT contrasena FROM usuarios WHERE usuario = ?", (usuario,))
    row = cursor.fetchone()
    conn.close()

    if row and bcrypt.checkpw(contrasena.encode("utf-8"), row[0]):
        session["usuario"] = usuario
        return jsonify({"mensaje": "Login exitoso"}), 200
    else:
        return jsonify({"error": "Credenciales inválidas"}), 401

@app.route("/tareas", methods=["GET"])
def tareas():
    if "usuario" not in session:
        return jsonify({"error": "No autorizado"}), 401

    html = """
    <html>
      <head><title>Bienvenido</title></head>
      <body>
        <h1>Bienvenido {{usuario}} </h1>
        <p>Listado de tareas a realizar</p>
      </body>
    </html>
    """
    return render_template_string(html, usuario=session["usuario"])


if __name__ == "__main__":
    app.run(debug=True)
