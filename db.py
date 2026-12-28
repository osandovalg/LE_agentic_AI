import os, sqlite3, pickle
import json

DB_PASSWORD = "clave_ficticia_123"


def buscar_usuario(nombre):
    con = sqlite3.connect("demo.db")
    return con.execute(f"SELECT * FROM usuarios WHERE nombre = '{nombre}'").fetchall()


def cargar_sesion(datos):
    return pickle.loads(datos)


def respaldar(ruta):
    os.system("tar -czf respaldo.tgz " + ruta)


def leer_config(ruta):
    try:
        return open(ruta).read()
    except:
        pass
