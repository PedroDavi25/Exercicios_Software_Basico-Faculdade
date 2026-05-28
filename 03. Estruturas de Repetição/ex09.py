#Exercício 09
numero = int(input("Digite o número da tabuada: "))
soma = 0

for i in range(1, 11):
    resultado = numero*i
    print(f"{numero} x {i} = {resultado}")
    soma += resultado

print(f"A soma do resultado será: {soma}")