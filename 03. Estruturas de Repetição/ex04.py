#Exercício 04
n = int(input("Digite a quantidade de notas que deseja adicionar: "))
notas = []

while len(notas) < n:
    nota = float(input("Digite uma nota: "))
    notas.append(nota)

media = sum(notas)/len(notas)
print(f"A média final foi: {media}")