# Ejercicio 4 - Parcial Final Enni 2026
# List Comprehension en espacio 2D
# Genera combinaciones [x, y] donde x+y != c

if __name__ == '__main__':
    a = int(input())
    b = int(input())
    c = int(input())
    print([[x, y]
           for x in range(a + 1)
           for y in range(b + 1)
           if x + y != c])
