# =====================================================
#   Sistema de Gestión de Notas Estudiantiles
#   Autor: Juan Sebastian Obregon
#   Institución: ENII - 2026
# =====================================================

def validar_nota(mensaje):
    """Solicita y valida que la nota esté entre 0.0 y 5.0"""
    while True:
        try:
            nota = float(input(mensaje))
            if 0.0 <= nota <= 5.0:
                return nota
            else:
                print("  ⚠ La nota debe estar entre 0.0 y 5.0. Intente de nuevo.")
        except ValueError:
            print("  ⚠ Ingrese un número válido.")

def calcular_promedio(nota1, nota2, nota3):
    """Calcula el promedio de tres notas"""
    return (nota1 + nota2 + nota3) / 3

def mostrar_resultado(nombre, promedio):
    """Muestra el resultado del estudiante"""
    print("\n" + "=" * 45)
    print(f"  Estudiante : {nombre}")
    print(f"  Promedio   : {promedio:.2f}")
    if promedio >= 3.0:
        print("  Resultado  : ✔ APROBADO")
    else:
        print("  Resultado  : ✘ REPROBADO")
    print("=" * 45)

def mostrar_resumen(estudiantes):
    """Muestra el resumen de todos los estudiantes"""
    print("\n" + "=" * 45)
    print("         RESUMEN FINAL DE ESTUDIANTES")
    print("=" * 45)
    aprobados = 0
    reprobados = 0
    for est in estudiantes:
        estado = "Aprobado" if est["promedio"] >= 3.0 else "Reprobado"
        print(f"  {est['nombre']:<20} {est['promedio']:.2f}  {estado}")
        if est["promedio"] >= 3.0:
            aprobados += 1
        else:
            reprobados += 1
    print("-" * 45)
    print(f"  Total estudiantes : {len(estudiantes)}")
    print(f"  Aprobados         : {aprobados}")
    print(f"  Reprobados        : {reprobados}")
    print("=" * 45)

def main():
    print("=" * 45)
    print("   SISTEMA DE GESTIÓN DE NOTAS ESTUDIANTILES")
    print("=" * 45)

    estudiantes = []

    while True:
        print("\n  MENÚ PRINCIPAL")
        print("  1. Registrar estudiante")
        print("  2. Ver resumen final")
        print("  3. Salir")
        opcion = input("\n  Seleccione una opción: ").strip()

        if opcion == "1":
            print("\n--- Registro de Estudiante ---")
            nombre = input("  Nombre del estudiante: ").strip()
            if not nombre:
                print("  ⚠ El nombre no puede estar vacío.")
                continue
            nota1 = validar_nota("  Ingrese nota 1: ")
            nota2 = validar_nota("  Ingrese nota 2: ")
            nota3 = validar_nota("  Ingrese nota 3: ")
            promedio = calcular_promedio(nota1, nota2, nota3)
            mostrar_resultado(nombre, promedio)
            estudiantes.append({"nombre": nombre, "promedio": promedio})

        elif opcion == "2":
            if not estudiantes:
                print("\n  ⚠ No hay estudiantes registrados aún.")
            else:
                mostrar_resumen(estudiantes)

        elif opcion == "3":
            if estudiantes:
                mostrar_resumen(estudiantes)
            print("\n  Gracias por usar el sistema. ¡Hasta luego!\n")
            break

        else:
            print("  ⚠ Opción no válida. Intente de nuevo.")

if __name__ == "__main__":
    main()
