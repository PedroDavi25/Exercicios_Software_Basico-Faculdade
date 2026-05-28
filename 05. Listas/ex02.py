# Exercício 02
numeros = []

for i in range(10):
    num = float(input(f"Digite o seu {i+1}º número: "))
    numeros.append(num)

print("Os números na ordem inversa foram: ")

for i in range(9, -1, -1):
    print(numeros[i])