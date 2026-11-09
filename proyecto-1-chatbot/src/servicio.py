"""El flujo de una conversación, compartido por todas las "puertas" del bot.

La API (api.py) y la página web (app.py) llaman a esta misma función, así la
lógica existe en un solo lugar. Si mañana cambia el flujo, se cambia acá y
las dos puertas se actualizan juntas.
"""

import memoria
from chat import MENSAJES_MAXIMOS, Chat


def conversar(ruta_bd, chat_id, texto, cliente=None):
    """Flujo: leer de la BD → trabajar en RAM → llamar al modelo → guardar en la BD."""
    # 1. Leer de la base de datos los últimos mensajes de este chat.
    historial = memoria.cargar_historial(ruta_bd, chat_id, MENSAJES_MAXIMOS)

    # 2. Armar un Chat en RAM con ese historial.
    chat = Chat(cliente=cliente)
    chat.historial = historial

    # 3. Guardar el mensaje del usuario antes de llamar al modelo,
    #    así no se pierde aunque OpenAI falle.
    memoria.guardar_mensaje(ruta_bd, chat_id, "user", texto)

    # 4. Llamar al modelo.
    texto_bot = chat.responder(texto)

    # 5. Guardar la respuesta del bot.
    memoria.guardar_mensaje(ruta_bd, chat_id, "assistant", texto_bot)
    return texto_bot
