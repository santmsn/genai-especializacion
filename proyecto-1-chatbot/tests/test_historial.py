import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from chat import Chat, recortar_historial  # noqa: E402


def test_recorta_a_los_ultimos_mensajes():
    mensajes = [{"role": "user", "content": str(i)} for i in range(15)]
    recortados = recortar_historial(mensajes, 10)
    assert len(recortados) == 10
    assert recortados[0]["content"] == "5"
    assert recortados[-1]["content"] == "14"


def test_no_recorta_si_hay_menos_mensajes():
    mensajes = [{"role": "user", "content": "hola"}]
    assert recortar_historial(mensajes, 10) == mensajes


def test_maximo_cero_devuelve_vacio():
    mensajes = [{"role": "user", "content": "hola"}]
    assert recortar_historial(mensajes, 0) == []


class ClienteFalso:
    """Imita la interfaz de OpenAI para probar sin gastar tokens."""

    def __init__(self):
        self.enviados = []
        self.chat = self
        self.completions = self

    def create(self, model, messages):
        self.enviados.append(list(messages))

        class Mensaje:
            content = "respuesta de prueba"

        class Opcion:
            message = Mensaje()

        class Respuesta:
            choices = [Opcion()]

        return Respuesta()


def test_el_system_prompt_va_en_cada_llamada():
    cliente = ClienteFalso()
    chat = Chat(system_prompt="regla fija", maximo=4, cliente=cliente)
    chat.responder("uno")
    chat.responder("dos")

    for enviado in cliente.enviados:
        assert enviado[0] == {"role": "system", "content": "regla fija"}


def test_el_historial_crece_y_se_recorta():
    cliente = ClienteFalso()
    chat = Chat(maximo=4, cliente=cliente)
    for i in range(5):
        chat.responder(f"mensaje {i}")

    assert len(chat.historial) == 4
    # La última llamada envía el system prompt más hasta 4 mensajes del historial.
    assert len(cliente.enviados[-1]) == 1 + 4
