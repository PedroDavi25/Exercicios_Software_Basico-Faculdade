matriz = [
    [5, 2, 3],
    [4, 10, 6],
    [7, 8, 15]
]

soma_diagonal = 0

for i in range(3):
    soma_diagonal += matriz[i][i]

print(f"A soma da diagonal principal é {soma_diagonal}")