# Ejercicio 5 - Evaluacion Final Enni 2026
# Split and Join: divide por espacios y une con guion (-)

def split_and_join(line):
    return "-".join(line.split(" "))

if __name__ == '__main__':
    line = input()
    result = split_and_join(line)
    print(result)
