import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import memoria  # noqa: E402


def test_guardar_y_cargar_en_orden(tmp_path):
    ruta = tmp_path / "prueba.db"
    memoria.guardar_mensaje(ruta, "ana", "user", "Hola")
    memoria.guardar_mensaje(ruta, "ana", "assistant", "¡Hola Ana!")

    assert memoria.cargar_historial(ruta, "ana", 10) == [
        {"role": "user", "content": "Hola"},
        {"role": "assistant", "content": "¡Hola Ana!"},
    ]


def test_cargar_respeta_el_limite_y_trae_los_mas_nuevos(tmp_path):
    ruta = tmp_path / "prueba.db"
    for i in range(5):
        memoria.guardar_mensaje(ruta, "ana", "user", f"mensaje {i}")

    historial = memoria.cargar_historial(ruta, "ana", 2)
    assert [m["content"] for m in historial] == ["mensaje 3", "mensaje 4"]


def test_los_chats_no_se_mezclan(tmp_path):
    ruta = tmp_path / "prueba.db"
    memoria.guardar_mensaje(ruta, "ana", "user", "Soy Ana")
    memoria.guardar_mensaje(ruta, "beto", "user", "Soy Beto")

    assert memoria.cargar_historial(ruta, "ana", 10) == [{"role": "user", "content": "Soy Ana"}]
    assert memoria.contar_conversaciones(ruta) == 2


def test_borrar_conversacion(tmp_path):
    ruta = tmp_path / "prueba.db"
    memoria.guardar_mensaje(ruta, "ana", "user", "Hola")
    memoria.guardar_mensaje(ruta, "ana", "assistant", "¡Hola!")

    assert memoria.borrar_conversacion(ruta, "ana") == 2
    assert memoria.cargar_historial(ruta, "ana", 10) == []


def test_texto_con_comillas_no_rompe_el_sql(tmp_path):
    ruta = tmp_path / "prueba.db"
    texto = "Robert'); DROP TABLE mensajes;--"
    memoria.guardar_mensaje(ruta, "ana", "user", texto)

    assert memoria.cargar_historial(ruta, "ana", 10)[0]["content"] == texto
