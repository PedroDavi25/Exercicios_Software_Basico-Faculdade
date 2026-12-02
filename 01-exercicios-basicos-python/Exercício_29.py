# 29) Faça um programa que peça 2 números inteiros e um número real. Calcule e mostre:
# O produto do dobro do primeiro com metade do segundo .
# A soma do triplo do primeiro com o terceiro.
# O terceiro elevado ao cubo.

#Entrada de Dados
num1 = int(input("Digite o primeiro numero inteiro: "))
num2 = int(input("Digite o segundo numero inteiro: "))
num3 = float(input("Digite um número real: "))

#Processamento de Dados
dobro = (num1*2) * (num2/2)
soma = (num1*3) + num3
elevado = num3**3

#Saída de Dados
print(f"O produto do dobro do primeiro com metade do segundo é {dobro}")
print(f"A soma do triplo do primeiro com o terceiro é {soma}")
print(f"O terceiro elevado ao cubo é {elevado}")