
from datetime import datetime
from abc import ABC, abstractmethod
import re

class EntidadBase(ABC):
   
    @abstractmethod
    def resumen(self) -> str:
        pass

class Tarea(EntidadBase):
    def __init__(self, titulo, contenido, fecha_vencimiento, completada = False):
        self.__titulo = titulo
        self.__contenido = contenido
        self.__fecha_vencimiento = fecha_vencimiento
        self.__completada = completada

    def get_titulo(self) -> str:
        return self.__titulo

    def get_contenido(self) -> str:
        return self.__contenido

    def get_fecha_vencimiento(self) -> datetime:
        return self.__fecha_vencimiento

    def get_completada(self) -> bool:
        return self.__completada

    def resumen(self) -> str:
        estado = "Completada" if self.__completada else "Pendiente"
        return f"[{estado}] {self.__titulo} (Vence: {self.__fecha_vencimiento})"

    def esta_caducada(self) -> bool:
        return self.__fecha_vencimiento < datetime.now()

    def marcar_completada(self) -> None:
        self.__completada = True

    def comprobar_vencimiento(self) -> str:
        if self.esta_caducada():
            return "La tarea ha caducado."
        return "La tarea aún está vigente."
    
    def comprobar_estado(self) -> str:
        if self.__completada:
            return "La tarea está completada."
        else:
            return "La tarea no está completada."

from . import models
from sqlalchemy.orm import Session

class GestorTareas:
    def __init__(self):
        self.__tareas = []
   
    def añadir_tarea(self, tarea: Tarea) -> None:
        self.__tareas.append(tarea)
        print(f"Tarea añadida con éxito: {tarea.get_titulo()}")
    
    def obtener_todas(self) -> list:
        return self.__tareas

    def filtrar_caducadas(self, lista_tareas_bd: list) -> list:
        caducadas = []
        for t in lista_tareas_bd:
            tarea_obj = Tarea(t.titulo, t.contenido, t.fecha_vencimiento, t.completada)
            if tarea_obj.esta_caducada():
                caducadas.append(t)
        return caducadas
 
