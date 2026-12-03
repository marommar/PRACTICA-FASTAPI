
from datetime import datetime

class Tarea:
    def __init__(self, titulo, contenido, fecha_vencimiento, completada = False):
        self.titulo = titulo
        self.contenido = contenido
        self.fecha_vencimiento = fecha_vencimiento
        self.completada = completada

    def esta_caducada(self) -> bool:
        return self.fecha_vencimiento < datetime.now()

    def marcar_completada(self) -> None:
        self.completada = True
       #print(f"Tarea '{self.titulo}' completada.") esto hay que añasdirlo en la respuesta http

    def comprobar_vencimiento(self) -> str:
        if self.esta_caducada():
            return "La tarea ha caducado."
        return "La tarea aún está vigente."
    
    def comprobar_estado(self) -> str:
        if self.completada:
            return "La tarea está completada."
        else:
            return "La tarea no está completada."


# if __name__ == "__main__":
#     t1=Tarea("cocinar", "macarrones", datetime(2026, 11, 29))
#     t2=Tarea("deberes","programacion", datetime(2026, 11, 20))
    
#     print(t1.esta_caducada())
#     print(t2.esta_caducada())
    

class GestorTareas:
    def __init__(self):
        self.tareas = []

    def añadir_tarea(self, tarea: Tarea) -> None:
        self.tareas.append(tarea)
        print(f"Tarea añadida con éxito: {tarea.titulo}")



 
