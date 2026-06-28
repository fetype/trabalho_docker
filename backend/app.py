from flask import Flask, jsonify, request
from flask_cors import CORS
import mysql.connector


app = Flask(__name__)
CORS(app)

def conectar():
    return mysql.connector.connect(
        host="mysql",
        user="root",
        password="root123",
        database="usuarios_db"
    )

@app.route("/users", methods=["GET"])
def listar_usuarios():

    conn = conectar()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM usuarios")

    usuarios = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(usuarios)

@app.route("/users", methods=["POST"])
def criar_usuario():

    dados = request.get_json()

    conn = conectar()
    cursor = conn.cursor()

    sql = """
    INSERT INTO usuarios (nome, email)
    VALUES (%s, %s)
    """

    cursor.execute(
        sql,
        (
            dados["nome"],
            dados["email"]
        )
    )

    conn.commit()

    cursor.close()
    conn.close()

    return jsonify(
        {
            "nome": dados["nome"],
            "email": dados["email"]
        }
    ), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)