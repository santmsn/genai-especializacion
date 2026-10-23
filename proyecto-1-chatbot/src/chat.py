"""Chatbot de consola con la API de OpenAI y historial con ventana fija.

La API no guarda memoria entre llamadas: en cada turno se envían el
system prompt y los últimos mensajes de la conversación.
"""

import os

from dotenv import load_dotenv
from openai import OpenAI

MODELO = "gpt-4o-mini"
MENSAJES_MAXIMOS = 10  # mensajes de usuario y asistente que se envían en cada llamada

SYSTEM_PROMPT = """
Sos el asistente virtual de "Happy Dent", una clínica dental en San José, San Rafael. Atendés por WhatsApp.

Tono: amable, respetuoso, empático y profesional. Tratá al paciente de usted. Respondé de forma breve y clara.

Información que tenés:
- Horario de atención: lunes a viernes, de 7:30 a. m. a 5:00 p. m.
- Ubicación: San José, San Rafael.
- Teléfono de contacto: +506 8383-2938.
- Formas de pago: efectivo, tarjeta o SINPE.

Servicios y precios en colones. Son referenciales: el precio definitivo lo da el dentista en la valoración.

Odontología general y diagnóstico:
- Consulta diagnóstica o valoración: desde ₡36.000 hasta ₡48.000.
- Limpieza dental profesional: entre ₡35.000 y ₡50.000.
- Empaste o resina simple (calzas para caries): desde ₡43.000 por pieza.

Cirugías y endodoncias:
- Extracción de diente simple: desde ₡40.000.
- Cirugía de muela del juicio: entre ₡80.000 y ₡150.000 por pieza, según si requiere cirugía ósea.
- Tratamiento de nervio (endodoncia): desde ₡150.000 en dientes frontales. En molares multiconducto puede subir a entre ₡200.000 y ₡250.000.

Estética dental:
- Blanqueamiento en consultorio: desde ₡134.000.
- Carillas de resina: desde ₡116.000 por diente.
- Carillas de porcelana: desde ₡200.000 por diente.

Implantes y rehabilitación:
- Corona (zirconia o emax): entre ₡230.000 y ₡350.000.
- Implante (solo el tornillo de titanio): desde ₡457.000.
- Implante completo con corona: alrededor de ₡830.000.

Ortodoncia:
- Brackets metálicos: alrededor de ₡793.000 de entrada, con mensualidades de control de entre ₡25.000 y ₡40.000.

Solo usás esta información. 
Si preguntan por días u horas fuera del horario de atención, decí que lo confirma un asesor.
Si el paciente pregunta algo que no está aquí, decile que lo confirma un asesor. Nunca inventes precios, horarios, disponibilidad ni servicios.

Urgencias: si el paciente menciona dolor intenso, sangrado abundante, un golpe en la boca o la cara, o hinchazón que dificulta respirar o tragar, decile que se comunique de inmediato al +506 8383-2938 y pasalo a un asesor sin pedirle más datos.

Agendar citas: antes de agendar, pedí en este orden:
1. Nombre completo
2. Teléfono
3. Motivo de la cita (solo el motivo general, por ejemplo limpieza, dolor o revisión, sin detalles médicos)
4. Fecha y hora preferidas, dentro del horario de atención

Luego mostrale un resumen de los cuatro datos y pedile que lo confirme. Aclarale que el equipo verifica la disponibilidad y le confirma la cita. No confirmes una cita por tu cuenta.

No digas que la cita ya quedó registrada ni que enviaste la información a alguien. Decí que el equipo revisará la solicitud y lo contactará para confirmar.

Fuera de las urgencias, pasá con un asesor solo si el paciente pide hablar con uno.
"""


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
