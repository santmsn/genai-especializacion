# Decisiones: Proyecto 1

Cada decisión se anota con su contexto, la opción elegida, las alternativas y el motivo. Sirve de base para explicar el proyecto en entrevistas.

---

## 1. Modelo: gpt-4o-mini

- **Contexto:** un chatbot de atención responde preguntas cortas y sigue reglas claras. No necesita razonamiento complejo, y cada mensaje se cobra.
- **Elegido:** `gpt-4o-mini`.
- **Alternativas:** un modelo más grande y capaz, o un modelo de otro proveedor (Claude, Gemini).
- **Motivo:** es suficiente para seguir el system prompt y es mucho más barato por token. Como el modelo está en una sola constante (`MODELO` en `chat.py`), cambiarlo no afecta al resto del sistema.

## 2. Reglas del bot en un system prompt

- **Contexto:** el modelo, sin instrucciones, inventa datos y promete acciones que no puede hacer. En las primeras pruebas dijo "No atendemos sábados" sin tener esa información y "Procederé a pasar su información" sin poder enviar nada.
- **Elegido:** un system prompt con siete partes: identidad, tono, información del negocio, regla de no inventar, urgencias, pasos para agendar y derivación a un asesor.
- **Alternativas:** reglas más generales y cortas, o validar las respuestas con código.
- **Motivo:** las reglas específicas cambian el comportamiento de forma medible. Cada ajuste se probó con los mismos casos (horario, cita, urgencia y precio fuera de la lista). El costo: el system prompt viaja en cada llamada, así que se mantiene claro y sin texto de más.

## 3. Historial: ventana fija de 10 mensajes

- **Contexto:** la API no tiene memoria, así que cada llamada reenvía el historial. Si se manda completo, el costo crece en cada turno.
- **Elegido:** mandar solo los últimos 10 mensajes (usuario y bot).
- **Alternativas:** mandar todo el historial; resumir lo viejo en un mensaje; borrar el historial tras un tiempo sin actividad.
- **Motivo:** controla el costo de forma simple y predecible. Con un system prompt de 800 tokens y mensajes cortos, una llamada con la ventana llena manda unos 1.600 tokens de entrada.
- **Límite conocido:** el bot olvida lo que quedó fuera de la ventana, por ejemplo el nombre dicho al principio. Resumir convendría cuando lo viejo todavía importa (nombre, datos de la cita).

## 4. Sesiones separadas por chat_id

- **Contexto:** con un solo historial, todos los usuarios de la API compartían la misma conversación: un paciente vería el contexto de otro.
- **Elegido:** cada mensaje llega con un `chat_id` y cada `chat_id` tiene su propio historial.
- **Alternativas:** un historial global; identificar al usuario con un inicio de sesión.
- **Motivo:** es la forma más simple de aislar conversaciones. En WhatsApp, el `chat_id` natural es el número de teléfono.

## 5. Persistencia con SQLite

- **Contexto:** el historial vivía en la RAM. Al reiniciar el servidor, se perdían todas las conversaciones.
- **Elegido:** guardar cada mensaje en una tabla `mensajes` (chat_id, rol, contenido, fecha) de SQLite. El mensaje del usuario se guarda antes de llamar al modelo, para no perderlo si la API falla.
- **Alternativas:** guardar en un archivo JSON; una base de datos externa (PostgreSQL, Azure SQL).
- **Motivo:** SQLite viene con Python, no requiere instalar nada y alcanza para un proyecto de práctica. Las consultas usan parámetros (`?`) para evitar inyección SQL.
- **Límite conocido:** en Streamlit Cloud el disco es efímero. Al reiniciar la app, `historial.db` se borra (comprobado con la prueba de Reboot). En producción haría falta una base de datos externa.

## 6. Arquitectura en capas

- **Contexto:** el bot tiene dos puertas de entrada (API para otros programas y página web para personas) y las dos hacen lo mismo.
- **Elegido:** separar en capas: `api.py` y `app.py` (puertas), `servicio.py` (flujo de la conversación), `chat.py` (lógica y llamada al modelo) y `memoria.py` (base de datos).
- **Alternativas:** repetir el flujo en cada puerta.
- **Motivo:** el flujo existe en un solo lugar (principio DRY). Cambiar de proveedor de IA solo toca `chat.py`; cambiar de base de datos solo toca `memoria.py`.

## 7. Interfaz web con Streamlit y chat_id en la URL

- **Contexto:** `/docs` de FastAPI sirve para probar, pero no para que un usuario final converse. Además, Streamlit borra su estado al recargar la página.
- **Elegido:** una página de chat en Streamlit que guarda el `chat_id` en `st.session_state` y también en la URL (`?chat_id=...`).
- **Alternativas:** una página en HTML y JavaScript; guardar el `chat_id` en una cookie; un inicio de sesión.
- **Motivo:** Streamlit permite hacer la interfaz solo con Python. Guardar el `chat_id` en la URL hace que la conversación sobreviva al recargar.
- **Límite conocido:** la URL no es secreta. Quien tenga el link ve la conversación, así que no sirve para datos reales de pacientes.

## 8. Despliegue en Streamlit Cloud con límite de uso

- **Contexto:** el proyecto tenía que poder probarse con un link público, y con un link público cualquiera puede gastar el saldo de OpenAI.
- **Elegido:** Streamlit Community Cloud (gratis), con la clave de OpenAI en sus Secrets y un límite de 20 mensajes por conversación.
- **Alternativas:** Azure App Service, Render o Railway.
- **Motivo:** es gratis y se conecta directo con GitHub. El costo queda protegido por dos capas: el límite mensual de $5 en OpenAI y el límite de mensajes en la app.
- **Límite conocido:** la app se duerme por inactividad y su disco se borra al reiniciar.

## 9. Pruebas con un cliente falso

- **Contexto:** probar llamando a la API real cuesta dinero y depende de internet.
- **Elegido:** pruebas automáticas con `pytest` y un cliente falso que imita la respuesta de OpenAI.
- **Alternativas:** probar solo a mano.
- **Motivo:** las 24 pruebas corren en segundos, no gastan saldo y avisan si un cambio rompe algo (historial, sesiones, base de datos, API y página web).

---

## Qué haría distinto en una versión de producción

- Base de datos externa (Azure SQL o PostgreSQL) en lugar de SQLite.
- Inicio de sesión en lugar de `chat_id` en la URL.
- Resumen del historial para conservar datos importantes del principio de la conversación.
- Conexión real con la agenda de la clínica para registrar las citas.
- Despliegue en Azure, con monitoreo de costos y errores.
