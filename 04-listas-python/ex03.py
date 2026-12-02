# Exercício 03
notas = []

for i in range(4):
    nt = float(input(f"Digite a {i+1}º nota: "))
    notas.append(nt)

media = sum(notas)/len(notas)

for i in notas:
    print(f"As notas foram: {i}")

print(f"A média total é: {media}")