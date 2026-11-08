"""Memoria permanente del chatbot con SQLite.

Esta capa guarda y lee el historial en un archivo de base de datos, así las
conversaciones sobreviven aunque se reinicie el servidor.

Tabla `mensajes`:
    id         número único de cada fila (clave primaria)
    chat_id    de quién es la conversación (por ejemplo, el teléfono)
    rol        "user" o "assistant": quién dijo el mensaje
    contenido  el texto del mensaje
    fecha      cuándo se guardó
"""

import sqlite3
from contextlib import closing

CREAR_TABLA = """
CREATE TABLE IF NOT EXISTS mensajes (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    chat_id   TEXT NOT NULL,
    rol       TEXT NOT NULL CHECK (rol IN ('user', 'assistant')),
    contenido TEXT NOT NULL,
    fecha     TEXT NOT NULL DEFAULT (datetime('now'))
)
"""


def _conectar(ruta):
    """Abre la base de datos (la crea si no existe) y se asegura de que la tabla exista."""
    conexion = sqlite3.connect(ruta)
    conexion.execute(CREAR_TABLA)
    return conexion


def guardar_mensaje(ruta, chat_id, rol, contenido):
    """CREATE: agrega una fila con un mensaje."""
    with closing(_conectar(ruta)) as conexion, conexion:
        # Los "?" son marcadores: sqlite3 pone los valores de forma segura.
        # Nunca armes el SQL pegando texto del usuario (riesgo de inyección SQL).
        conexion.execute(
            "INSERT INTO mensajes (chat_id, rol, contenido) VALUES (?, ?, ?)",
            (chat_id, rol, contenido),
        )


def cargar_historial(ruta, chat_id, limite):
    """READ: devuelve los últimos `limite` mensajes de un chat, del más viejo al más nuevo.

    Ya vienen con el formato que pide la API: [{"role": ..., "content": ...}].
    """
    with closing(_conectar(ruta)) as conexion:
        filas = conexion.execute(
            "SELECT rol, contenido FROM mensajes "
            "WHERE chat_id = ? ORDER BY id DESC LIMIT ?",
            (chat_id, limite),
        ).fetchall()
    # La consulta trae los más nuevos primero; los damos vuelta para respetar el orden.
    return [{"role": rol, "content": contenido} for rol, contenido in reversed(filas)]


def borrar_conversacion(ruta, chat_id):
    """DELETE: borra todos los mensajes de un chat. Devuelve cuántos borró."""
    with closing(_conectar(ruta)) as conexion, conexion:
        cursor = conexion.execute("DELETE FROM mensajes WHERE chat_id = ?", (chat_id,))
        return cursor.rowcount


def contar_conversaciones(ruta):
    """Cuántos chat_id distintos hay guardados."""
    with closing(_conectar(ruta)) as conexion:
        (total,) = conexion.execute("SELECT COUNT(DISTINCT chat_id) FROM mensajes").fetchone()
    return total
