# Ejercicio 2 - Parcial Final Enni 2026
# Funcion que recibe dos numeros y retorna su multiplicacion

def multiplicar(a, b):
    return a * b

if __name__ == '__main__':
    num1 = int(input("Ingrese el primer numero: "))
    num2 = int(input("Ingrese el segundo numero: "))
    resultado = multiplicar(num1, num2)
    print(resultado)
