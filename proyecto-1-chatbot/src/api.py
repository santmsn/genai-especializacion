"""API web del chatbot con FastAPI.

Convierte el bot de consola en un servicio: cualquier programa (una página
web, WhatsApp, n8n) puede mandarle un mensaje por HTTP y recibir la respuesta.

Correr desde la carpeta proyecto-1-chatbot:
    uvicorn api:app --reload --app-dir src
Documentación interactiva para probarla:
    http://127.0.0.1:8000/docs
"""

from fastapi import FastAPI
from pydantic import BaseModel

from chat import Chat

app = FastAPI(title="Happy Dent Bot")

# Limitación conocida: hay un solo Chat para todos, así que todas las
# personas comparten el mismo historial. Lo resolvemos más adelante con sesiones.
_chat = None


def obtener_chat():
    """Crea el Chat la primera vez que se usa (así /salud funciona sin clave)."""
    global _chat
    if _chat is None:
        _chat = Chat()
    return _chat


class Mensaje(BaseModel):
    """Lo que el cliente manda: un JSON como {"texto": "Hola"}."""

    texto: str


class Respuesta(BaseModel):
    """Lo que la API devuelve: un JSON como {"respuesta": "..."}."""

    respuesta: str


@app.get("/salud")
def salud():
    """Endpoint de prueba: confirma que el servidor está encendido."""
    return {"estado": "ok"}


@app.post("/chat", response_model=Respuesta)
def conversar(mensaje: Mensaje):
    """Recibe un mensaje del usuario y devuelve la respuesta del bot."""
    texto_bot = obtener_chat().responder(mensaje.texto)
    return Respuesta(respuesta=texto_bot)
