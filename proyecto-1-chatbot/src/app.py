"""Página web del chatbot con Streamlit.

Correr desde la carpeta proyecto-1-chatbot:
    streamlit run src/app.py

Idea clave de Streamlit: cada vez que el usuario hace algo (escribe un mensaje,
toca un botón), el archivo entero se vuelve a ejecutar de arriba a abajo.
Lo que tiene que sobrevivir entre ejecuciones se guarda en st.session_state.
"""

import os
import uuid

import streamlit as st

import memoria
import servicio

RUTA_BD = os.getenv("RUTA_BD", "historial.db")


def nuevo_chat_id():
    """Un identificador al azar para cada conversación web, por ejemplo web-3f9a1c2b."""
    return f"web-{uuid.uuid4().hex[:8]}"


st.set_page_config(page_title="Happy Dent", page_icon="🦷")
st.title("🦷 Happy Dent")
st.caption("Asistente virtual de práctica. No agenda citas reales.")

# session_state sobrevive a las re-ejecuciones, pero se borra al recargar la página.
# Por eso el chat_id también se guarda en la URL (?chat_id=...): al recargar,
# el navegador vuelve a mandar la misma dirección y recuperamos la conversación.
#
# Ojo: la URL no es secreta. Quien tenga el link puede ver la conversación.
# Para un sistema real con pacientes, esto se reemplaza por un inicio de sesión.
if "chat_id" not in st.session_state:
    st.session_state.chat_id = st.query_params.get("chat_id") or nuevo_chat_id()
st.query_params["chat_id"] = st.session_state.chat_id
chat_id = st.session_state.chat_id

with st.sidebar:
    st.write("Conversación actual:")
    st.code(chat_id)
    if st.button("Nueva conversación"):
        st.session_state.chat_id = nuevo_chat_id()
        st.rerun()

# Mostrar lo que ya se habló, leyendo desde la base de datos.
for mensaje in memoria.cargar_historial(RUTA_BD, chat_id, 1000):
    with st.chat_message(mensaje["role"]):
        st.markdown(mensaje["content"])

# Cuadro para escribir. Devuelve el texto cuando el usuario presiona Enter.
texto = st.chat_input("Escribí tu mensaje")
if texto:
    with st.chat_message("user"):
        st.markdown(texto)

    with st.chat_message("assistant"):
        with st.spinner("Escribiendo..."):
            respuesta = servicio.conversar(RUTA_BD, chat_id, texto)
        st.markdown(respuesta)
