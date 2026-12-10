
# Create your views here.
from django.shortcuts import render
def lista(request):
    tareas = [
       {"id":1, "titulo": "estudiar django", "hecha": False},
       {"id":2, "titulo": "practicar HTML", "hecha": True}, 
       ]
    return render(request, "tareas/lista.html", {"tareas": tareas})

