#Exercício 06
escolha = 'S'

while escolha == 'S':
    notas = []
    for i in range(2):
        nota = float(input(f"Digite a {i+1}ª nota: "))
        notas.append(nota)

    media = sum(notas)/len(notas)
    print(f"A média final foi: {media}")

    escolha = input("Deseja realizar outra média? (S/N): ").upper()



