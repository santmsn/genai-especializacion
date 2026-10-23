# Roadmap: Generative AI + Cloud

Objetivo: llegar a ser Generative AI + Cloud Engineer con criterio de senior. No se trata solo de construir proyectos, sino de entender por qué cada decisión es correcta y poder explicarla sin ayuda.

## Cómo se usa este roadmap

Cada etapa tiene tres partes que se hacen en orden:

1. **Entender.** Estudiar los conceptos y escribir una explicación propia en `notas/`, con tus palabras.
2. **Construir.** Hacer el proyecto y dejarlo desplegado, con su README y `DECISIONES.md`.
3. **Demostrar.** Pasar el punto de control: explicar los temas sin mirar el código ni las notas. Si no podés, volvés a la parte 1.

No se avanza a la siguiente etapa sin pasar el punto de control.

Ritmo sugerido: 6 a 8 horas por semana, repartidas en tres sesiones. Una para conceptos (1 h), una para construir (2 a 3 h) y una corta para explicar en voz alta o por escrito lo que aprendiste (30 min).

---

## Etapa 0: Fundamentos

**Período:** ahora hasta el fin del cuatrimestre 4 (2027)

**Entender**
- Python: funciones, clases, archivos, JSON, manejo de errores, entornos virtuales (`venv`) y pruebas con `pytest`.
- Git y GitHub: commits pequeños, ramas, README y `.gitignore`.
- Qué es un LLM en la práctica: tokens, ventana de contexto, costo por uso, temperatura y alucinaciones.
- Por qué la API no tiene memoria: cada llamada necesita el historial completo.

**Construir**
- Repositorio `genai-especializacion` con estructura y documentación (ya hecho).
- Primeros scripts que llaman a la API desde Python.

**Punto de control**
- Explicar en dos minutos por qué la API no recuerda la conversación y qué se manda en cada llamada.
- Explicar qué es un token y por qué un mismo mensaje en español cuesta más que en inglés.

---

## Etapa 1: Chatbot con API (Proyecto 1)

**Período:** cuatrimestres 4 a 5 (2027)

**Entender**
- Roles de los mensajes: `system`, `user` y `assistant`.
- System prompt: cómo definir reglas claras y qué hacer cuando el modelo no sabe algo.
- Historial: ventana fija, resumen o por sesión. Ventajas y costos de cada una.
- Costos: cómo se calcula el gasto por conversación.
- Backend con FastAPI y frontend con Streamlit.
- Cloud, nivel fundamentos: qué es un proveedor cloud, regiones, pago por uso y modelos IaaS, PaaS y SaaS.

**Construir**
- Chatbot de consola con historial de 10 mensajes (ya hecho).
- Versión con FastAPI y una interfaz en Streamlit.
- Publicado en Streamlit Cloud, con link de demo.
- Plantilla de system prompt para North Motion, probada con Happy Dent.
- Certificación AZ-900 (fundamentos de Azure).

**Punto de control**
- Explicar por qué elegiste ventana fija y cuándo convendría resumir.
- Calcular a mano el costo aproximado de una conversación de 50 mensajes.
- Explicar qué hace cada parte de un system prompt y por qué la regla de "no inventar" es la más importante.

---

## Etapa 2: RAG (Proyecto 2)

**Período:** cuatrimestres 6 a 7 (2028)

**Entender**
- Embeddings: qué representan y cómo se comparan con similitud coseno.
- Chunking: cómo partir documentos y por qué el tamaño del fragmento afecta la respuesta.
- Bases vectoriales: qué hacen y cuándo alcanza con una local.
- Recuperación y generación: qué trae el buscador y qué responde el modelo.
- Evaluación: cómo medir si la respuesta está respaldada por el documento.
- Estadística básica para evaluar resultados (los cursos de datos de estos cuatrimestres ayudan).

**Construir**
- Sistema RAG sobre documentos reales, por ejemplo el catálogo o las políticas de un cliente de North Motion.
- Conjunto de 20 preguntas de prueba con respuestas esperadas, para medir la calidad.
- Despliegue público y diagrama de arquitectura en el README.
- Certificación AI-900 (fundamentos de IA en Azure).

**Punto de control**
- Explicar por qué un RAG puede responder mal aunque el modelo sea bueno, y cómo lo diagnosticarías.
- Mostrar los resultados de las 20 preguntas y explicar qué mejoró al cambiar el tamaño de los fragmentos.

---

## Etapa 3: Agentes (Proyecto 3)

**Período:** cuatrimestres 8 a 9 (2028 a 2029)

**Entender**
- Tool use o function calling: cómo el modelo elige una herramienta y qué devuelve.
- El ciclo del agente: pensar, elegir herramienta, ejecutar, observar y repetir.
- Control del agente: límite de iteraciones, validación de lo que hace y confirmación antes de acciones irreversibles.
- Seguridad: inyección de prompt y permisos mínimos para cada herramienta.
- Observabilidad: registros de cada paso para saber por qué el agente tomó una decisión.
- Cuándo no conviene un agente: si un flujo fijo resuelve el problema, es más barato y más confiable.

**Construir**
- Agente que consulta un CRM (Google Sheets o Airtable), crea un lead si no existe y actualiza sus datos.
- Integración con WhatsApp a través de n8n o Evolution API.
- Despliegue en Azure y gestión de secretos con Azure Key Vault.
- Certificación AZ-104 (administración de Azure).

**Punto de control**
- Explicar qué pasa si el agente falla a mitad de una tarea y cómo se recupera.
- Explicar cuánto cuesta una tarea completa del agente y qué parte del costo se puede reducir.

---

## Etapa 4: Fine-tuning y producción (Proyecto 4)

**Período:** cuatrimestres 10 a 11 (2029)

**Entender**
- Dataset: calidad antes que cantidad, separación entre entrenamiento, validación y prueba, y overfitting.
- Cuándo usar cada técnica: prompt, RAG o fine-tuning. Un error común es hacer fine-tuning cuando un buen prompt ya alcanza.
- Evaluación contra una línea base: si el modelo ajustado no supera al original, no sirve.
- Operación en producción: versionado de modelos, monitoreo, costos de inferencia y degradación con el tiempo.
- Datos personales: cómo proteger datos de clientes. En Costa Rica aplica la Ley 8968 de protección de datos personales.
- Arquitectura en Azure y servicios de IA gestionados.

**Construir**
- Clasificador de leads (caliente, tibio, frío) entrenado con datos reales anonimizados.
- API desplegada con monitoreo y un reporte de evaluación que compare contra el modelo base.
- Análisis de costo: cuánto cuesta el modelo ajustado frente a usar un modelo general con prompt.
- Certificación AZ-305 (diseño de soluciones de Azure).

**Punto de control**
- Explicar en qué casos no conviene hacer fine-tuning, aunque sea técnicamente posible.
- Explicar qué métricas usarías para saber si el modelo empeoró en producción.

---

## Etapa 5: Senior

**Período:** cuatrimestre 12 y los primeros años de práctica profesional

**Qué separa a un senior**
- Diseña una solución completa, desde el requerimiento hasta producción, y puede defender cada decisión con números.
- Estima costo, latencia y riesgos antes de construir.
- Mide la calidad con evaluaciones y detecta regresiones antes de que lleguen a los usuarios.
- Trata la seguridad como parte del diseño: secretos, datos personales e inyección de prompt.
- Ha llevado al menos un sistema a producción con usuarios reales y ha atendido sus fallas.
- Documenta y enseña: las decisiones quedan escritas y otras personas pueden entenderlas.

**Construir**
- Portafolio completo con los cuatro proyectos desplegados, y al menos un caso real de North Motion con clientes que lo usan.
- Blog o videos que explican las decisiones de cada proyecto.
- Certificación AI-102 (Azure AI Engineer Associate).

**Punto de control**
- Presentar un proyecto de punta a punta en 20 minutos: problema, arquitectura, decisiones, costos, evaluación y lo que harías distinto.

---

## Línea paralela: North Motion

Estos hitos avanzan junto con las etapas de la carrera.

| Etapa | Hito de North Motion |
|---|---|
| 0 | Piloto con CC (sin costo) funcionando como caso de prueba |
| 1 | Plantillas de prompt por rubro, probadas con Happy Dent |
| 2 | Bot que responde con documentos del cliente |
| 3 | Agente que actualiza el CRM y el dashboard |
| 4 | Calificación de leads y medición de conversiones |
| 5 | Clientes pagados y caso de éxito publicado |

**Decisiones que hay que tomar en el camino**
- Construir software propio o seguir con herramientas como n8n y Google Sheets. Define cuánto tiempo toma cada hito.
- Cumplir con la Ley 8968 antes de guardar datos reales de clientes en el CRM.
- Usar el protocolo de lanzamiento ágil para cada entrega.

---

## Hitos de tiempo estimados

| Año | Carrera | Cloud | North Motion |
|---|---|---|---|
| 2026 (oct a dic) | Etapa 0 | Conceptos base | Piloto con CC |
| 2027 | Etapa 1 (cuatrimestres 4 a 5) y parte de la 2 | AZ-900, AI-900 | Plantillas y primer cliente |
| 2028 | Etapa 2 y 3 (cuatrimestres 6 a 9) | AZ-104 | Bot con documentos y agente CRM |
| 2029 | Etapa 4 y 5 (cuatrimestres 10 a 12) | AZ-305, AI-102 | Clientes pagados |

Los tiempos dependen del ritmo de trabajo y de decisiones como el cambio de empleo. El orden de las etapas no cambia.
