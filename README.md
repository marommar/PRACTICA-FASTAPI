# API de Gestión de Tareas con FastAPI

Aplicación web desarrollada en Python con **FastAPI**, **SQLAlchemy** (PostgreSQL) y **Pydantic**, aplicando principios de Programación Orientada a Objetos (abstracción, herencia y encapsulamiento) para la gestión y persistencia de tareas, con contenedores Docker, que contienen a su vez a la API y a la base de datos, el volumen que almacena los datos de la base de datos y ambas imagenes compartiendo una misma red.

La aplicación consiste en una API que permite agendar tareas con título, contenido, fecha límite y estado de finalización (completada o pendiente).

---

## Estructura del proyecto

~~~text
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
├── Dockerfile           # Instrucciones para construir la imagen Docker de la API
├── docker-compose.yml   # Configuración para orquestar la API y la base de datos
└── README.md            # Documentación del proyecto
~~~


## Endpoints Disponibles

* **`POST /tareas`** — Crea una nueva tarea tras validar los datos de entrada.
  * **Respuestas:** `201 Created` | `422 Unprocessable Content`

* **`GET /tareas/{id}`** — Obtiene el detalle de una tarea específica por su ID.
  * **Respuestas:** `200 OK` | `404 Not Found`

* **`PUT /tareas/{id}/completar`** — Marca una tarea existente como completada.
  * **Respuestas:** `200 OK` | `404 Not Found`

* **`GET /tareas/caducadas`** — Devuelve el listado de tareas cuya fecha límite ya venció.
  * **Respuestas:** `200 OK`

* **`DELETE /tareas/{id}`** — Elimina una tarea de la base de datos por su ID.
  * **Respuestas:** `200 OK` | `404 Not Found`