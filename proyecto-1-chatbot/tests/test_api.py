import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from fastapi.testclient import TestClient  # noqa: E402

import api  # noqa: E402
from test_historial import ClienteFalso  # noqa: E402
from chat import Chat  # noqa: E402

cliente_http = TestClient(api.app)


def test_salud_responde_ok():
    respuesta = cliente_http.get("/salud")
    assert respuesta.status_code == 200
    assert respuesta.json() == {"estado": "ok"}


def test_chat_devuelve_la_respuesta_del_bot():
    # Usamos el cliente falso para no llamar a OpenAI ni gastar saldo.
    api._chat = Chat(cliente=ClienteFalso())
    respuesta = cliente_http.post("/chat", json={"texto": "Hola"})
    assert respuesta.status_code == 200
    assert respuesta.json() == {"respuesta": "respuesta de prueba"}


def test_chat_sin_texto_da_error_422():
    respuesta = cliente_http.post("/chat", json={})
    assert respuesta.status_code == 422
