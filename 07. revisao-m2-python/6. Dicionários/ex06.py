alunos = {}

for i in range(3):
    nome = input(f"Digite o nome do {i+1}º aluno: ")
    nota = float(input(f"Digite a nota do {i+1}º aluno: "))
    alunos[nome] = nota 

melhor_aluno = max(alunos, key=alunos.get)
maior_nota = alunos[melhor_aluno]

print(f"O aluno com a maior nota é {melhor_aluno} com a nota {maior_nota:.1f}")
