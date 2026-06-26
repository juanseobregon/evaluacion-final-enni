# Ejercicio 6 - Evaluacion Final Enni 2026
# Convertir JSON a diccionario Python e imprimir el valor de "nombre"

import json

# Parte 1: Crear diccionario en Python
estudiante = {
    "nombre": "Maria Garcia",
    "edad": 20,
    "carrera": "Ingenieria de Sistemas",
    "activo": True,
    "materias": ["Python", "Bases de Datos", "Redes"],
    "promedio": 4.5,
    "beca": None
}

# Parte 2: Python -> JSON
estudiante_json = json.dumps(estudiante, indent=4, sort_keys=True)
print("=== Estudiante en formato JSON ===")
print(estudiante_json)

# Parte 3: JSON -> Python
texto_json = '{"nombre":"Carlos Perez","edad":22,"carrera":"Diseno Grafico"}'
otro_estudiante = json.loads(texto_json)
print("\n=== Conversion JSON -> Python ===")
print("Nombre del estudiante:", otro_estudiante["nombre"])
