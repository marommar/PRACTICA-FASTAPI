
from fastapi import FastAPI, HTTPException, Request, status
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.exceptions import RequestValidationError
from fastapi.encoders import jsonable_encoder
from api import schemas, models
from api.managers import GestorTareas, Tarea
from .database import SessionLocal, engine
from api.database import SessionLocal
from .managers import GestorTareas, Tarea
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

models.Base.metadata.create_all(bind=engine)
logger.info("Base de datos SQLite inicializada y tablas verificadas.")

app = FastAPI(
    title="Practica gestion de tareas con FastAPI",
    description="Aplicacion web para la lista de tareas",
    version="1.0.0"
)

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    errores = jsonable_encoder(exc.errors())
    logger.warning(f"Error de validación (400) en {request.method} {request.url.path}: {errores}")
    return JSONResponse(
        status_code=400,
        content={"detail": "Datos de entrada incorrectos", "errores": errores},
    )

gestor = GestorTareas()

@app.get("/", response_class=HTMLResponse)
def inicio():
    logger.info("Acceso a la página de inicio (GET /)")
    html_content = """
    <html>
        <head>
            <title>Practica gestion de tareas con FastAPI</title>
        </head>
        <body>
            <h1>Bienvenido a la aplicacion web para la lista de tareas</h1>
            <p>Esta aplicacion permite gestionar tus tareas de manera eficiente.</p>
            <p>Consulta la documentación interactiva en <a href="/docs">/docs</a>.</p>
        </body>
    </html>
    """
    return HTMLResponse(content=html_content, status_code=200)

@app.get("/tareas")
def obtener_tareas():
    db = SessionLocal()
    try:
        tareas = db.query(models.TareaDB).all()
        logger.info(f"Se han consultado {len(tareas)} tareas")
        return {"tareas": tareas}
    finally:
        db.close()

@app.get("/tareas/caducadas")
def obtener_tareas_caducadas():
    db = SessionLocal()
    try:
        todas_las_tareas = db.query(models.TareaDB).all()
        caducadas = gestor.filtrar_caducadas(todas_las_tareas)
        logger.info(f"Se han encontrado {len(caducadas)} tareas caducadas")
        return {"tareas_caducadas": caducadas}
    finally:
        db.close()

@app.get("/tareas/{tarea_id}")
def obtener_tarea(tarea_id: int):
    db = SessionLocal()
    try:
        tarea = db.query(models.TareaDB).filter(models.TareaDB.id == tarea_id).first()
        if tarea is not None:
            logger.info(f"Tarea encontrada: {tarea.titulo}")
            return {"tarea": tarea}
        else:
            logger.warning(f"Tarea con id {tarea_id} no encontrada")
            raise HTTPException(status_code=404, detail="Tarea no encontrada")
    finally:
        db.close()

@app.post("/tareas", status_code=201)
def crear_tarea(crear_tarea: schemas.CrearTarea):
    db = SessionLocal()
    try:
       
        nueva = Tarea(
            titulo=crear_tarea.titulo,
            contenido=crear_tarea.contenido,
            fecha_vencimiento=crear_tarea.fecha_vencimiento,
            completada=crear_tarea.completada
        )
        gestor.añadir_tarea(nueva)

        nueva_tarea = models.TareaDB()
        nueva_tarea.titulo = nueva.get_titulo()
        nueva_tarea.contenido = nueva.get_contenido()
        nueva_tarea.fecha_vencimiento = nueva.get_fecha_vencimiento()
        nueva_tarea.completada = nueva.get_completada()

        db.add(nueva_tarea)
        db.commit()
        db.refresh(nueva_tarea)

        logger.info(f"Tarea creada con exito: {nueva_tarea.titulo} (ID: {nueva_tarea.id})")
        return {"mensaje": "Tarea creada con éxito", "tarea": nueva_tarea}
    finally:
        db.close()
    
@app.put("/tareas/{tarea_id}/completar")
def completar_tarea(tarea_id: int):
    db = SessionLocal()
    try:
        tarea_bd = db.query(models.TareaDB).filter(models.TareaDB.id == tarea_id).first()
        if tarea_bd is None:
            logger.warning(f"No se pudo completar: tarea {tarea_id} no existe")
            raise HTTPException(status_code=404, detail="Tarea no encontrada")

        tarea_poo = Tarea(tarea_bd.titulo, tarea_bd.contenido, tarea_bd.fecha_vencimiento, tarea_bd.completada)
        tarea_poo.marcar_completada()

        tarea_bd.completada = tarea_poo.get_completada()
        db.commit()
        db.refresh(tarea_bd)

        logger.info(f"Tarea {tarea_id} marcada como completada")
        return {"mensaje": f"Tarea '{tarea_bd.titulo}' completada.", "tarea": tarea_bd}
    finally:
        db.close()

@app.delete("/tareas/{tarea_id}")
def eliminar_tarea(tarea_id: int):
    db = SessionLocal()
    try:
        tarea_bd = db.query(models.TareaDB).filter(models.TareaDB.id == tarea_id).first()
        if tarea_bd is None:
            logger.warning(f"No se pudo eliminar: tarea {tarea_id} no existe")
            raise HTTPException(status_code=404, detail="Tarea no encontrada")

        db.delete(tarea_bd)
        db.commit()
        logger.info(f"Tarea {tarea_id} eliminada correctamente")
        return {"mensaje": "Tarea eliminada con éxito"}
    finally:
        db.close()