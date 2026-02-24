from django.http import JsonResponse
import json
from django.views.decorators.csrf import csrf_exempt

# Simulacion de base de datos en memoria
equipos = [
    {
        "id": 1,
        "nombre": "Real Madrid",
        "pais": "España",
        "estadio": "Santiago Bernabéu"
    },
    {
        "id": 2,
        "nombre": "Barcelona",
        "pais": "España",
        "estadio": "Camp Nou"
    },
    {
        "id": 3,
        "nombre": "Manchester United",
        "pais": "Inglaterra",
        "estadio": "Old Trafford"
    },
    {
        "id": 4,
        "nombre": "Bayern Munich",
        "pais": "Alemania",
        "estadio": "Allianz Arena"
    },
    {
        "id": 5,
        "nombre": "Juventus",
        "pais": "Italia",
        "estadio": "Allianz Stadium"
    },
    {
        "id": 6,
        "nombre": "Paris Saint-Germain",
        "pais": "Francia",
        "estadio": "Parc des Princes"
    }
]

@csrf_exempt
def equipos_view(request):
    if request.method == "GET":
        return JsonResponse(equipos, safe=False, status=200)
    
    elif request.method == "POST":
        data = json.loads(request.body)

        nuevo_equipo = {
            "id": len(equipos) + 1,
            "nombre": data["nombre"],
            "pais": data["pais"],
            "estadio": data["estadio"]
        }

        equipos.append(nuevo_equipo)

        return JsonResponse(nuevo_equipo, status=201)
    
    elif request.method == "PUT":
        data = json.loads(request.body)
        equipo_id = data.get("id")

        for equipo in equipos:
            if equipo["id"] == equipo_id:
                equipo["nombre"] = data.get("nombre", equipo["nombre"])
                equipo["pais"] = data.get("pais", equipo["pais"])
                equipo["estadio"] = data.get("estadio", equipo["estadio"])

                return JsonResponse(equipo, status=200)

        return JsonResponse({"error": "Equipo no encontrado"}, status=404)
    
    elif request.method == "DELETE":
        data = json.loads(request.body)
        equipo_id = data.get("id")
        
        for equipo in equipos:
            if equipo["id"] == equipo_id:
                equipos.remove(equipo)
                return JsonResponse({"Mensaje": "Equipo eliminado"}, status=200)
            
        return JsonResponse({"error": "Equipo no encontrado"}, status=404)