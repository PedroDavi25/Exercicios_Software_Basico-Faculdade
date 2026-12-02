# Exercício 10
vetor1 = []
vetor2 = []
vetor3 = []

print("Digite os valores do primeiro vetor:")
for i in range (10):
    num = int(input(f"Digite o {i+1}º elemento:"))
    vetor1.append(num)

print("Digite os valores do segundo vetor:")
for i in range (10):
    num = int(input(f"Digite o {i+1}º elemento:"))
    vetor2.append(num)

for i in range(10):
    vetor3.append(vetor1[i])
    vetor3.append(vetor2[i])

print("\nTerceiro vetor intercalado:")
for num in vetor3:
    print(num, end=" ")