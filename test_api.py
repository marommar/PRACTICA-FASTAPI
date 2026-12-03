import requests
from datetime import datetime, timedelta
import time

URL_BASE = "http://127.0.0.1:8000"

print("--- INICIANDO PRUEBAS DE LA API DE TAREAS ---\n")

# 1. Crear una tarea válida (POST)
fecha_futura = (datetime.now() + timedelta(days=3)).isoformat()
datos_tarea = {
    "titulo": "Hacer la compra",
    "contenido": "Comprar leche, pan y huevos",
    "fecha_vencimiento": fecha_futura
}

respuesta_post = requests.post(f"{URL_BASE}/tareas", json=datos_tarea)
print("1. POST /tareas -> Código:", respuesta_post.status_code)
assert respuesta_post.status_code == 201

tarea_creada = respuesta_post.json()["tarea"]
id_tarea = tarea_creada["id"]
print("   Tarea creada con ID:", id_tarea, "| Contenido:", tarea_creada["contenido"])


# 2. Crear una tarea con fecha pasada para probar luego las caducadas (POST)
tarea_caducada = {
    "titulo": "Tarea vencida",
    "contenido": "Esta tarea tiene fecha anterior a hoy",
    "fecha_vencimiento": (datetime.now() - timedelta(days=2)).isoformat(),
    "completada": False,
}
respuesta_caducada = requests.post(f"{URL_BASE}/tareas", json=tarea_caducada)
print("\n2. POST /tareas (caducada) -> Código:", respuesta_caducada.status_code)
assert respuesta_caducada.status_code == 400


# 3. Enviar una petición con datos incorrectos esperando código 400 (POST)
datos_incorrectos = {
    "titulo": "   ",  # Título vacío (debe fallar)
    "contenido": "Contenido cualquiera",
    "fecha_vencimiento": fecha_futura
}

respuesta_error = requests.post(f"{URL_BASE}/tareas", json=datos_incorrectos)
print("\n3. POST /tareas (datos inválidos) -> Código:", respuesta_error.status_code)
assert respuesta_error.status_code == 400


# 4. Obtener la tarea creada por su ID y comprobar sus datos (GET)
respuesta_get = requests.get(f"{URL_BASE}/tareas/{id_tarea}")
print(f"\n4. GET /tareas/{id_tarea} -> Código:", respuesta_get.status_code)
assert respuesta_get.status_code == 200
assert respuesta_get.json()["tarea"]["titulo"] == "Hacer la compra"
print("   Datos verificados:", respuesta_get.json()["tarea"])


# 5. Marcar la tarea como completada (PUT)
respuesta_put = requests.put(f"{URL_BASE}/tareas/{id_tarea}/completar")
print(f"\n5. PUT /tareas/{id_tarea}/completar -> Código:", respuesta_put.status_code)
assert respuesta_put.status_code == 200
assert respuesta_put.json()["tarea"]["completada"] is True
print("   Estado completada:", respuesta_put.json()["tarea"]["completada"])


# 6. Consultar la lista de tareas caducadas (GET)
respuesta_lista_caducadas = requests.get(f"{URL_BASE}/tareas/caducadas")
print("\n6. GET /tareas/caducadas -> Código:", respuesta_lista_caducadas.status_code)
assert respuesta_lista_caducadas.status_code == 200
lista_caducadas = respuesta_lista_caducadas.json()["tareas_caducadas"]
assert isinstance(lista_caducadas, list)
print("   Total de tareas caducadas encontradas:", len(lista_caducadas))


# 7. Eliminar la tarea de prueba (DELETE) y verificar que ya no existe (404)
respuesta_delete = requests.delete(f"{URL_BASE}/tareas/{id_tarea}")
print(f"\n7. DELETE /tareas/{id_tarea} -> Código:", respuesta_delete.status_code)
assert respuesta_delete.status_code == 200

respuesta_no_existe = requests.get(f"{URL_BASE}/tareas/{id_tarea}")
print(f"   Comprobación tras borrar (GET) -> Código:", respuesta_no_existe.status_code)
assert respuesta_no_existe.status_code == 404

print("\n--- TODAS LAS PRUEBAS HAN FINALIZADO CORRECTAMENTE ---")