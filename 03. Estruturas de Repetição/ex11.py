#Exercício 11
notas = []
aprovados = 0

for i in range(5):
    nota_aluno = float(input(f"Digite a {i+1}º nota: "))
    notas.append(nota_aluno)


media = sum(notas) / len(notas)

maior = max(notas)

menor = min(notas)

for nota in notas:
    if nota >= 6:
        aprovados+=1

print(f"\nA média final foi: {media}")
print(f"\nA maior nota é {maior}")
print(f"\nA menor nota é {menor}")
print(f"\nA quantidades de alunos aprovados é: {aprovados}")