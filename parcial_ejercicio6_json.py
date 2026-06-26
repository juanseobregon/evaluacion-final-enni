# Ejercicio 6 - Parcial Final Enni 2026
# Convertir JSON a diccionario Python e imprimir el valor de "carrera"

import json

texto_json = '{"nombre":"Laura Gomez","edad":19,"carrera":"Ingenieria Industrial"}'
estudiante = json.loads(texto_json)

print("Carrera:", estudiante["carrera"])
