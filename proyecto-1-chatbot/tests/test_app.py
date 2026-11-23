import os
import sys

RAIZ_SRC = os.path.join(os.path.dirname(__file__), "..", "src")
sys.path.insert(0, RAIZ_SRC)

from streamlit.testing.v1 import AppTest  # noqa: E402

import memoria  # noqa: E402
import servicio  # noqa: E402

RUTA_APP = os.path.join(os.path.dirname(__file__), "..", "app.py")


def test_la_pagina_carga_sin_errores(tmp_path, monkeypatch):
    monkeypatch.setenv("RUTA_BD", str(tmp_path / "prueba.db"))
    app = AppTest.from_file(RUTA_APP).run()

    assert not app.exception
    assert app.title[0].value == "🦷 Happy Dent"


def test_el_chat_id_de_la_url_recupera_la_conversacion(tmp_path, monkeypatch):
    # Simula recargar la página: la conversación está en la BD y el chat_id viene en la URL.
    ruta = str(tmp_path / "prueba.db")
    monkeypatch.setenv("RUTA_BD", ruta)
    memoria.guardar_mensaje(ruta, "web-abc123", "user", "Quiero una limpieza")

    app = AppTest.from_file(RUTA_APP)
    app.query_params["chat_id"] = "web-abc123"
    app.run()

    assert not app.exception
    assert "Quiero una limpieza" in [m.value for m in app.markdown]


def test_sin_chat_id_en_la_url_se_crea_uno_nuevo(tmp_path, monkeypatch):
    monkeypatch.setenv("RUTA_BD", str(tmp_path / "prueba.db"))
    app = AppTest.from_file(RUTA_APP).run()

    assert app.session_state["chat_id"].startswith("web-")


def test_mandar_un_mensaje_muestra_la_respuesta(tmp_path, monkeypatch):
    ruta = str(tmp_path / "prueba.db")
    monkeypatch.setenv("RUTA_BD", ruta)

    # Reemplazamos la llamada al modelo para no gastar saldo, pero sí guardamos en la BD.
    def conversar_falso(ruta_bd, chat_id, texto, cliente=None):
        memoria.guardar_mensaje(ruta_bd, chat_id, "user", texto)
        memoria.guardar_mensaje(ruta_bd, chat_id, "assistant", "respuesta de prueba")
        return "respuesta de prueba"

    monkeypatch.setattr(servicio, "conversar", conversar_falso)

    app = AppTest.from_file(RUTA_APP).run()
    app.chat_input[0].set_value("Hola").run()

    assert not app.exception
    textos = [m.value for m in app.markdown]
    assert "Hola" in textos
    assert "respuesta de prueba" in textos


def test_al_llegar_al_limite_no_deja_escribir_mas(tmp_path, monkeypatch):
    ruta = str(tmp_path / "prueba.db")
    monkeypatch.setenv("RUTA_BD", ruta)
    monkeypatch.setenv("MAX_MENSAJES_POR_CHAT", "2")
    for i in range(2):
        memoria.guardar_mensaje(ruta, "web-lleno", "user", f"mensaje {i}")
        memoria.guardar_mensaje(ruta, "web-lleno", "assistant", "ok")

    app = AppTest.from_file(RUTA_APP)
    app.query_params["chat_id"] = "web-lleno"
    app.run()

    assert not app.exception
    assert len(app.chat_input) == 0
    assert "límite" in app.info[0].value
