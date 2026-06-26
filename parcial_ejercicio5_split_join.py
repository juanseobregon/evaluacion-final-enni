# Ejercicio 5 - Parcial Final Enni 2026
# Split and Join: divide por coma (,) y une con pipe (|)

def split_and_join(line):
    return "|".join(line.split(","))

if __name__ == '__main__':
    line = input()
    result = split_and_join(line)
    print(result)
