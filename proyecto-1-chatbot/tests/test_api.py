import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from fastapi.testclient import TestClient  # noqa: E402

import api  # noqa: E402
from test_historial import ClienteFalso  # noqa: E402

cliente_http = TestClient(api.app)


@pytest.fixture(autouse=True)
def api_limpia():
    """Antes de cada prueba: sin conversaciones y con cliente falso (sin gastar saldo)."""
    api.sesiones.clear()
    api.cliente_llm = ClienteFalso()
    yield
    api.sesiones.clear()


def test_salud_responde_ok():
    respuesta = cliente_http.get("/salud")
    assert respuesta.status_code == 200
    assert respuesta.json()["estado"] == "ok"


def test_chat_devuelve_la_respuesta_del_bot():
    respuesta = cliente_http.post("/chat", json={"chat_id": "506111", "texto": "Hola"})
    assert respuesta.status_code == 200
    assert respuesta.json() == {"chat_id": "506111", "respuesta": "respuesta de prueba"}


def test_cada_paciente_tiene_su_propio_historial():
    cliente_http.post("/chat", json={"chat_id": "paciente_a", "texto": "Soy Ana"})
    cliente_http.post("/chat", json={"chat_id": "paciente_a", "texto": "Quiero una limpieza"})
    cliente_http.post("/chat", json={"chat_id": "paciente_b", "texto": "Soy Beto"})

    historial_a = [m["content"] for m in api.sesiones["paciente_a"].historial]
    historial_b = [m["content"] for m in api.sesiones["paciente_b"].historial]

    assert "Soy Ana" in historial_a
    assert "Soy Beto" not in historial_a
    assert historial_b == ["Soy Beto", "respuesta de prueba"]


def test_borrar_conversacion():
    cliente_http.post("/chat", json={"chat_id": "506111", "texto": "Hola"})
    respuesta = cliente_http.delete("/chat/506111")
    assert respuesta.json() == {"chat_id": "506111", "borrado": True}
    assert "506111" not in api.sesiones


def test_chat_sin_chat_id_da_error_422():
    respuesta = cliente_http.post("/chat", json={"texto": "Hola"})
    assert respuesta.status_code == 422


def test_chat_con_texto_vacio_da_error_422():
    respuesta = cliente_http.post("/chat", json={"chat_id": "506111", "texto": ""})
    assert respuesta.status_code == 422
