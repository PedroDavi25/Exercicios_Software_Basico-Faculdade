#Exercício 03
num = int(input("Digite um número inteiro: "))

divisor = 1
quantidade = 0

while divisor <= num:

    if num % divisor == 0:
        quantidade += 1

    divisor+=1

if quantidade == 2:
    print("É primo")
else:
    print("Não é primo")