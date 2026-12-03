
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse

from api import schemas
from . import models
from .database import SessionLocal, engine
from api.database import SessionLocal
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Practica gestion de tareas con FastAPI",
    description="Aplicacion web para la lista de tareas",
    version="1.0.0"
)

@app.get("/")
def inicio():
    html_content = """
    <html>
        <head>
            <title>Practica gestion de tareas con FastAPI</title>
        </head>
        <body>
            <h1>Bienvenido a la aplicacion web para la lista de tareas</h1>
            <p>Esta aplicacion permite gestionar tus tareas de manera eficiente.</p>
        </body>
    </html>
    """
    return HTMLResponse(content=html_content, status_code=200)



@app.get("/tareas")
def obtener_tareas():
  tareas = models.TareaDB()
  print(f"Tarea: {tareas.titulo}, Contenido: {tareas.contenido}, Fecha de vencimiento: {tareas.fecha_vencimiento}, Completada: {tareas.completada}")
  return {"tarea": tareas.__dict__}

@app.get("/tareas/{tarea_id}")
def obtener_tarea(tarea_id: int):
    tarea = models.TareaDB()
    if tarea.id == tarea_id:
        print(f"Tarea encontrada: {tarea.titulo}, Contenido: {tarea.contenido}, Fecha de vencimiento: {tarea.fecha_vencimiento}, Completada: {tarea.completada}")
        return {"tarea": tarea.__dict__}
    else:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")  



@app.post("/añadir-tareas")
def crear_tarea(CrearTarea: schemas.Creartarea):
    

    db = SessionLocal()
    
    nuevaTarea = models.TareaDB()
    nuevaTarea.titulo = CrearTarea.titulo
    nuevaTarea.contenido = CrearTarea.contenido
    nuevaTarea.fecha_vencimiento = CrearTarea.fecha_vencimiento
    nuevaTarea.completada = CrearTarea.completada

    db.add(nuevaTarea)
    db.commit()
    db.refresh(nuevaTarea)
    db.close()

    print(f"Tarea creada: {nuevaTarea.titulo},\
           Contenido: {nuevaTarea.contenido},\
            Fecha de vencimiento: {nuevaTarea.fecha_vencimiento}, Completada: {nuevaTarea.completada}")
    return {"mensaje": "Tarea creada con éxito", "tarea": nuevaTarea.__dict__}