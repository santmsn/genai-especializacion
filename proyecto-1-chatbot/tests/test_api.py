import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from fastapi.testclient import TestClient  # noqa: E402

import api  # noqa: E402
import memoria  # noqa: E402
from test_historial import ClienteFalso  # noqa: E402

cliente_http = TestClient(api.app)


@pytest.fixture(autouse=True)
def api_limpia(tmp_path):
    """Antes de cada prueba: base de datos nueva y cliente falso (sin gastar saldo)."""
    api.RUTA_BD = str(tmp_path / "prueba.db")
    api.cliente_llm = ClienteFalso()
    yield


def test_salud_responde_ok():
    respuesta = cliente_http.get("/salud")
    assert respuesta.status_code == 200
    assert respuesta.json()["estado"] == "ok"


def test_chat_devuelve_la_respuesta_del_bot():
    respuesta = cliente_http.post("/chat", json={"chat_id": "506111", "texto": "Hola"})
    assert respuesta.status_code == 200
    assert respuesta.json() == {"chat_id": "506111", "respuesta": "respuesta de prueba"}


def test_el_chat_queda_guardado_en_la_base_de_datos():
    cliente_http.post("/chat", json={"chat_id": "ana", "texto": "Soy Ana"})

    assert memoria.cargar_historial(api.RUTA_BD, "ana", 10) == [
        {"role": "user", "content": "Soy Ana"},
        {"role": "assistant", "content": "respuesta de prueba"},
    ]


def test_el_historial_sobrevive_entre_peticiones():
    # Cada petición crea un Chat nuevo en RAM: el historial tiene que venir de la BD.
    cliente_http.post("/chat", json={"chat_id": "ana", "texto": "Soy Ana"})
    cliente_http.post("/chat", json={"chat_id": "ana", "texto": "¿Cómo me llamo?"})

    ultima_llamada = api.cliente_llm.enviados[-1]
    contenidos = [m["content"] for m in ultima_llamada]
    assert "Soy Ana" in contenidos


def test_cada_paciente_tiene_su_propio_historial():
    cliente_http.post("/chat", json={"chat_id": "ana", "texto": "Soy Ana"})
    cliente_http.post("/chat", json={"chat_id": "beto", "texto": "Soy Beto"})

    contenidos_beto = [m["content"] for m in api.cliente_llm.enviados[-1]]
    assert "Soy Ana" not in contenidos_beto


def test_ver_historial():
    cliente_http.post("/chat", json={"chat_id": "ana", "texto": "Hola"})
    respuesta = cliente_http.get("/chat/ana/historial")
    assert len(respuesta.json()["mensajes"]) == 2


def test_borrar_conversacion():
    cliente_http.post("/chat", json={"chat_id": "506111", "texto": "Hola"})
    respuesta = cliente_http.delete("/chat/506111")
    assert respuesta.json() == {"chat_id": "506111", "borrado": True, "mensajes_borrados": 2}


def test_chat_sin_chat_id_da_error_422():
    respuesta = cliente_http.post("/chat", json={"texto": "Hola"})
    assert respuesta.status_code == 422


def test_chat_con_texto_vacio_da_error_422():
    respuesta = cliente_http.post("/chat", json={"chat_id": "506111", "texto": ""})
    assert respuesta.status_code == 422
