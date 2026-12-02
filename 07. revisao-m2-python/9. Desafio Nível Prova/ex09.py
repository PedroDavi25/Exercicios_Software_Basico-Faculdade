alunos = []
notas = {}

while True:
    dados = input("Digite o nome dos alunos (Digite 'fim' para encerrar): ").capitalize()

    if dados == 'Fim':
        break

    alunos.append(dados)

for aluno in alunos:
    nota = float(input(f"Digite a nota do aluno {aluno}: "))
    notas[aluno] = nota

for aluno, nota in notas.items():
    if nota >= 7:
        print(f"Aprovado: {aluno} - Nota: {nota}")