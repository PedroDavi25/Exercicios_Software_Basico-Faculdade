#Exercício 05
numero = int(input("Digite o número da tabuada: "))

while numero > 0:
    for i in range(1, 11):
        total = numero * i
        print(f"{numero} x {i} = {total}")

    numero = 0