#Exercício 01
termos = int(input("Digite a quantidade de termos que você deseja: "))

a = 1
b = 1
contador = 0

while contador < termos:
    print(a, end=" ")

    proximo = a + b
    a = b
    b = proximo

    contador += 1
