"""Chatbot de consola con la API de OpenAI y historial con ventana fija.

La API no guarda memoria entre llamadas: en cada turno se envían el
system prompt y los últimos mensajes de la conversación.
"""

import os

from dotenv import load_dotenv
from openai import OpenAI

MODELO = "gpt-4o-mini"
MENSAJES_MAXIMOS = 10  # mensajes de usuario y asistente que se envían en cada llamada

SYSTEM_PROMPT = (
    "Sos un asistente virtual amable y claro. "
    "Respondé en español, de forma breve, y no inventes datos que no conozcas."
)


def recortar_historial(mensajes, maximo=MENSAJES_MAXIMOS):
    """Devuelve solo los últimos `maximo` mensajes. Los más viejos se descartan."""
    if maximo <= 0:
        return []
    return mensajes[-maximo:]


class Chat:
    def __init__(self, system_prompt=SYSTEM_PROMPT, maximo=MENSAJES_MAXIMOS, cliente=None):
        load_dotenv()
        self.cliente = cliente or OpenAI()  # toma OPENAI_API_KEY del entorno
        self.system = {"role": "system", "content": system_prompt}
        self.maximo = maximo
        self.historial = []

    def responder(self, texto_usuario):
        self.historial.append({"role": "user", "content": texto_usuario})
        self.historial = recortar_historial(self.historial, self.maximo)

        respuesta = self.cliente.chat.completions.create(
            model=MODELO,
            messages=[self.system, *self.historial],
        )
        texto_bot = respuesta.choices[0].message.content

        self.historial.append({"role": "assistant", "content": texto_bot})
        self.historial = recortar_historial(self.historial, self.maximo)
        return texto_bot


def main():
    if not os.getenv("OPENAI_API_KEY") and not os.path.exists(".env"):
        print("Falta OPENAI_API_KEY. Copiá .env.example a .env y poné tu clave.")
        return

    chat = Chat()
    print("Chatbot listo. Escribí 'salir' para terminar.\n")
    while True:
        texto = input("Vos: ").strip()
        if not texto:
            continue
        if texto.lower() == "salir":
            break
        print(f"Bot: {chat.responder(texto)}\n")


if __name__ == "__main__":
    main()
