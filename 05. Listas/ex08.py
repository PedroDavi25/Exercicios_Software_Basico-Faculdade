# Exercício 08
altura = []
idade = []

for i in range(5):
    print(f"Pessoa {i+1}")
    alt = float(input("Digite a sua altura: "))
    altura.append(alt)

    idd = int(input("Digite a sua idade: "))
    idade. append(idd)

print("\nIdades e alturas na ordem inversa:")

for i in range(4, -1, -1):
    print(f"Idade: {idade[i]} | Altura: {altura[i]}")