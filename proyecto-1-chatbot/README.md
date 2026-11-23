# Proyecto 1: Chatbot con API

Asistente virtual de una clínica dental de práctica ("Happy Dent") que responde por consola, por una API web o por una página de chat, usando la API de OpenAI. Guarda el historial de cada conversación en una base de datos.

## Objetivo

- Llamar a la API de un modelo de lenguaje desde Python.
- Controlar el comportamiento del bot con un system prompt (reglas de negocio, no inventar datos).
- Manejar el historial: ventana fija, sesiones por conversación y persistencia en base de datos.
- Exponer el bot con un backend (FastAPI) y una interfaz web (Streamlit).

## Stack

- Python
- OpenAI API (`gpt-4o-mini`)
- FastAPI + Uvicorn
- Streamlit
- SQLite
- pytest

## Arquitectura

```
 Navegador (Streamlit)     WhatsApp / n8n (FastAPI)
          ↓                        ↓
       app.py                  src/api.py         ← dos puertas
          └──────────┬─────────────┘
               src/servicio.py                    ← un solo flujo
              ↓              ↓
        src/chat.py     src/memoria.py
              ↓              ↓
           OpenAI       historial.db
```

## Cómo correrlo

```bash
cd proyecto-1-chatbot
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # y poné tu OPENAI_API_KEY dentro
```

Después elegí una de las tres formas:

| Forma | Comando | Dónde |
|---|---|---|
| Consola | `python src/chat.py` | En la Terminal |
| API web | `uvicorn api:app --reload --app-dir src` | http://127.0.0.1:8000/docs |
| Página de chat | `streamlit run app.py` | http://localhost:8501 |

## Pruebas

Las pruebas no llaman a la API ni gastan tokens: usan un cliente falso.

```bash
pytest tests/
```

## Estructura del código

- `app.py`: página de chat con Streamlit. `chat_id` en la URL y límite de mensajes por conversación.
- `src/api.py`: API web con FastAPI (`/chat`, `/salud`, historial y borrado por `chat_id`).
- `src/servicio.py`: flujo de una conversación, compartido por la API y la página.
- `src/chat.py`: clase `Chat` con el system prompt, la ventana de historial y la llamada a OpenAI.
- `src/memoria.py`: lectura y escritura del historial en SQLite.
- `tests/`: pruebas de cada capa.

## Limitaciones conocidas

- En Streamlit Cloud, `historial.db` se borra cuando la app se reinicia. Para producción haría falta una base de datos externa.
- El `chat_id` va en la URL: quien tenga el link ve la conversación. No es apto para datos reales de pacientes.
- El bot no agenda citas reales: solo recolecta los datos.
