from django.shortcuts import render, redirect 
from django.views.decorators.http import require_POST
from . import api
import requests 

# Create your views here.

def lista(request):
    tareas = [
       {"id":1, "titulo": "estudiar django", "hecha": False},
       {"id":2, "titulo": "practicar HTML", "hecha": True}, 
       ]
    return render(request, "tareas/lista.html", {"tareas": tareas})

@require_POST
def crear(request):
    titulo = request.POST["titulo"]
    api.crear_tarea(titulo)
    return redirect("lista")

@require_POST
def completar(request, tarea_id):
    api.completar(tarea_id)
    return redirect("lista")




 

