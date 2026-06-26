# Ejercicio 4 - Evaluacion Final Enni 2026
# List Comprehension en espacio 3D
# Genera coordenadas [i, j, k] donde i+j+k != n

if __name__ == '__main__':
    x = int(input())
    y = int(input())
    z = int(input())
    n = int(input())
    print([[i, j, k]
           for i in range(x + 1)
           for j in range(y + 1)
           for k in range(z + 1)
           if i + j + k != n])
