# Exercício 01
lista = []

for i in range(5):
    num = int(input(f"Digite o seu {i+1}º número: "))
    lista.append(num)

print("Os números digitados foram: ")
for num in lista:
    print(num, end=" ")