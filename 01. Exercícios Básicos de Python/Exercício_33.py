# 33) Faça um programa para uma loja de tintas. O programa deverá pedir o tamanho em metros quadrados da área a ser pintada. Considere que a cobertura da tinta é de 1 litro para cada 3 metros quadrados e que a tinta é vendida em latas de 18 litros, que custam R$ 80,00. Informe ao usuário a quantidades de latas de tinta a serem compradas e o preço total.

import math

#Entrada de Dados
metros = float(input("Digite o valor do metro quadrado da área a ser pintada: "))

#Processamento de Dados
cobertura = metros/3
tinta = math.ceil(cobertura/18)
preco = tinta * 80

#Saída de Dados
print(f"Será necessário {tinta} latas de tinta, {cobertura} litros necessários, resultando em R${preco}.")