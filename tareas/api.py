import requests

from django.conf import settings

TIMEOUT = 5 

def listar():
    respuesta = requests.get(f"{settings.API_URL}/tareas", timeout=TIMEOUT)
    respuesta.raise_for_status()
    return respuesta.json() 

def crear_tarea(titulo: str):
    tarea = {"titulo": titulo, "realizada": False}
    respuesta = requests.post(f"{settings.API_URL}/tareas", json=tarea, timeout=TIMEOUT)
    respuesta.raise_for_status()
    return respuesta.json()

def eliminar(tarea_id: int):
    respuesta = requests.delete(f"{settings.API_URL}/tareas/{tarea_id}", timeout=TIMEOUT)
    respuesta.raise_for_status()

