"""API web del chatbot con FastAPI.

Convierte el bot de consola en un servicio: cualquier programa (una página
web, WhatsApp, n8n) puede mandarle un mensaje por HTTP y recibir la respuesta.

Correr desde la carpeta proyecto-1-chatbot:
    uvicorn api:app --reload --app-dir src
Documentación interactiva para probarla:
    http://127.0.0.1:8000/docs
"""

from fastapi import FastAPI
from pydantic import BaseModel, Field

from chat import Chat

app = FastAPI(title="Happy Dent Bot")

# El "archivero": un Chat (con su propio historial) por cada chat_id.
# Ejemplo: {"50670852228": Chat(...), "50688887777": Chat(...)}
#
# Limitación conocida: vive en la memoria RAM. Si se reinicia el servidor,
# se borran todas las conversaciones. Más adelante lo pasamos a una base de datos.
sesiones = {}

# Permite reemplazar el cliente de OpenAI en las pruebas, para no gastar saldo.
cliente_llm = None


def obtener_chat(chat_id):
    """Devuelve el Chat de ese paciente. Si es la primera vez que escribe, lo crea."""
    if chat_id not in sesiones:
        sesiones[chat_id] = Chat(cliente=cliente_llm)
    return sesiones[chat_id]


class Mensaje(BaseModel):
    """Lo que el cliente manda: {"chat_id": "50670852228", "texto": "Hola"}."""

    chat_id: str = Field(min_length=1, description="Identifica la conversación, por ejemplo el teléfono")
    texto: str = Field(min_length=1)


class Respuesta(BaseModel):
    """Lo que la API devuelve: {"chat_id": "...", "respuesta": "..."}."""

    chat_id: str
    respuesta: str


@app.get("/salud")
def salud():
    """Endpoint de prueba: confirma que el servidor está encendido."""
    return {"estado": "ok", "conversaciones_activas": len(sesiones)}


@app.post("/chat", response_model=Respuesta)
def conversar(mensaje: Mensaje):
    """Recibe un mensaje y responde usando solo el historial de ese chat_id."""
    chat = obtener_chat(mensaje.chat_id)
    texto_bot = chat.responder(mensaje.texto)
    return Respuesta(chat_id=mensaje.chat_id, respuesta=texto_bot)


@app.delete("/chat/{chat_id}")
def borrar_conversacion(chat_id: str):
    """Borra el historial de un paciente, por ejemplo al cerrar la atención."""
    existia = sesiones.pop(chat_id, None) is not None
    return {"chat_id": chat_id, "borrado": existia}
