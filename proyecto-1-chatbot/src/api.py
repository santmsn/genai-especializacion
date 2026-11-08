"""API web del chatbot con FastAPI.

Convierte el bot de consola en un servicio: cualquier programa (una página
web, WhatsApp, n8n) puede mandarle un mensaje por HTTP y recibir la respuesta.

Correr desde la carpeta proyecto-1-chatbot:
    uvicorn api:app --reload --app-dir src
Documentación interactiva para probarla:
    http://127.0.0.1:8000/docs
"""

import os

from fastapi import FastAPI
from pydantic import BaseModel, Field

import memoria
from chat import MENSAJES_MAXIMOS, Chat

app = FastAPI(title="Happy Dent Bot")

# Archivo de la base de datos. Se crea solo la primera vez.
RUTA_BD = os.getenv("RUTA_BD", "historial.db")

# Permite reemplazar el cliente de OpenAI en las pruebas, para no gastar saldo.
cliente_llm = None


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
    return {"estado": "ok", "conversaciones_guardadas": memoria.contar_conversaciones(RUTA_BD)}


@app.post("/chat", response_model=Respuesta)
def conversar(mensaje: Mensaje):
    """Flujo: leer de la BD → trabajar en RAM → llamar al modelo → guardar en la BD."""
    # 1. Leer de la base de datos los últimos mensajes de este paciente.
    historial = memoria.cargar_historial(RUTA_BD, mensaje.chat_id, MENSAJES_MAXIMOS)

    # 2. Armar un Chat en RAM con ese historial.
    chat = Chat(cliente=cliente_llm)
    chat.historial = historial

    # 3. Guardar el mensaje del paciente antes de llamar al modelo,
    #    así no se pierde aunque OpenAI falle.
    memoria.guardar_mensaje(RUTA_BD, mensaje.chat_id, "user", mensaje.texto)

    # 4. Llamar al modelo.
    texto_bot = chat.responder(mensaje.texto)

    # 5. Guardar la respuesta del bot.
    memoria.guardar_mensaje(RUTA_BD, mensaje.chat_id, "assistant", texto_bot)

    return Respuesta(chat_id=mensaje.chat_id, respuesta=texto_bot)


@app.get("/chat/{chat_id}/historial")
def ver_historial(chat_id: str):
    """Muestra los mensajes guardados de un paciente (útil para revisar o para un CRM)."""
    return {"chat_id": chat_id, "mensajes": memoria.cargar_historial(RUTA_BD, chat_id, 1000)}


@app.delete("/chat/{chat_id}")
def borrar_conversacion(chat_id: str):
    """Borra el historial de un paciente, por ejemplo al cerrar la atención."""
    borrados = memoria.borrar_conversacion(RUTA_BD, chat_id)
    return {"chat_id": chat_id, "borrado": borrados > 0, "mensajes_borrados": borrados}
