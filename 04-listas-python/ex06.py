# Exercício 06
medias = []
aprovados = 0

for i in range(10):
    print(f"Aluno {1+i}º")

    notas_aluno = []

    for j in range(4):
        nota = float(input(f"Digite a {j+1}º nota: "))
        notas_aluno.append(nota)

    media = sum(notas_aluno)/len(notas_aluno)
    arredondamento = round(media,1)
    medias.append(arredondamento)
    if media >= 7:
        aprovados += 1

print("\nAs médias dos alunos foram:")
for i in range(len(medias)):
    print(f"Aluno {i+1}: média = {medias[i]}")

print(f"\nQuantidade de alunos com média maior ou igual a 7.0: {aprovados}")