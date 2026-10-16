# Proyecto 1: Chatbot con API

Chatbot que responde por consola o web usando la API de OpenAI, con historial de conversación.

## Objetivo

- Llamar a la API de un modelo de lenguaje desde Python.
- Manejar un system prompt y un historial de mensajes.
- Exponer el chatbot con un backend (FastAPI o Flask) y una interfaz (Streamlit).

## Stack

- Python
- OpenAI API
- FastAPI o Flask
- Streamlit

## Cómo correrlo

```bash
cd proyecto-1-chatbot
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # y poné tu OPENAI_API_KEY dentro
python src/chat.py
```

## Pruebas

Las pruebas no llaman a la API ni gastan tokens: usan un cliente falso.

```bash
pytest tests/
```

## Estructura del código

- `src/chat.py`: clase `Chat` con system prompt, historial de ventana fija y el bucle de consola.
- `tests/test_historial.py`: verifica el recorte del historial y que el system prompt viaje en cada llamada.

## Resultados

Pendiente.
