# API de Gestión de Tareas con FastAPI

Aplicación web desarrollada en Python con **FastAPI**, **SQLAlchemy** (SQLite) y **Pydantic**, aplicando principios de Programación Orientada a Objetos (abstracción, herencia y encapsulamiento) para la gestión y persistencia de tareas.

---

## Estructura del proyecto

```text
practica-fastapi/
├── api/
│   ├── __init__.py
│   ├── database.py      # Configuración del motor SQLite y sesiones de SQLAlchemy
│   ├── models.py        # Modelo ORM TareaDB para la base de datos
│   ├── schemas.py       # Esquema CrearTarea y validadores de Pydantic
│   ├── managers.py      # Clases POO: EntidadBase, Tarea y GestorTareas
│   └── main.py          # Endpoints de la API, logs y manejo de excepciones
├── test_python.py       # Script de pruebas automáticas con requests
├── requirements.txt     # Dependencias del proyecto
└── README.md            # Documentación del proyecto

La aplicación consiste en una API que permite agendar tareas con título, contenido, fecha límite y estado de finalización (completada o pendiente).