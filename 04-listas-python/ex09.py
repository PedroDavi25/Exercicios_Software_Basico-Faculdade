# Exercício 09
numeros = []
soma_quadrados = 0

for i in range(10):
    num = int(input(f"Digite o {i+1}º número inteiro: "))
    numeros.append(num)

    soma_quadrados += num**2

print("\nOs números digitados foram:")
for num in numeros:
    print(num, end=" ")

print(f"\nSoma dos quadrados: {soma_quadrados}")