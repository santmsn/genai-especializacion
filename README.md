# GenAI Especialización

Repositorio con los cuatro proyectos de la especialización en Generative AI del Bachillerato en Ingeniería en IA. Cada proyecto se documenta mientras se construye.

## Proyectos

| # | Proyecto | Cuatrimestres | Estado |
|---|---|---|---|
| 1 | Chatbot con API (OpenAI, historial, Streamlit) | 4-5 | Terminado ([demo](https://happydent-santmsn.streamlit.app)) |
| 2 | Sistema RAG sobre documentos propios | 6-7 | Pendiente |
| 3 | Agente autónomo con herramientas | 8-9 | Pendiente |
| 4 | Fine-tuning + despliegue en producción | 10-11 | Pendiente |

## Estructura

```
genai-especializacion/
├── README.md              índice general (este archivo)
├── notas/                 conceptos explicados con mis palabras
├── proyecto-1-chatbot/    README, DECISIONES.md y código
├── proyecto-2-rag/
├── proyecto-3-agente/
└── proyecto-4-finetuning/
```

## Convenciones

- Cada proyecto tiene su `README.md` (cómo correrlo y qué hace) y su `DECISIONES.md` (por qué se eligió cada cosa).
- Las claves de API nunca se suben. Van en `.env`, que está en `.gitignore`.
- Los commits son pequeños y con mensaje claro.
- Cada proyecto cierra con un tag de versión, por ejemplo `v1.0-proyecto1`.
