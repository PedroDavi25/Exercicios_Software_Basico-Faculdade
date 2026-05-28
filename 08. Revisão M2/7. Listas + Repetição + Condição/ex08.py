maiores = 0

matriz = [
    [2, 4, 6],
    [8, 10, 12],
    [14, 16, 18]
]

for linha in matriz:
    for numero in linha:
        if numero > 10:
            maiores += 1

print(f"A quantidade de números maiores que 10 é: {maiores}")
    