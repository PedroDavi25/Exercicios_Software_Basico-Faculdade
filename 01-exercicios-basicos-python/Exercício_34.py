# 34) Faça um programa para uma loja de tintas. O programa deverá pedir o tamanho em metros quadrados da área a ser pintada. Considere que a cobertura da tinta é de 1 litro para cada 6 metros quadrados e que a tinta é vendida em latas de 18 litros, que custam R$ 80,00 ou em galões de 3,6 litros, que custam R$ 25,00. Informe ao usuário as quantidades de tinta a serem compradas e os respectivos preços em 3 situações: comprar apenas latas de 18 litros; comprar apenas galões de 3,6 litros;misturar latas e galões, de forma que o desperdício de tinta seja menor. Acrescente 10% de folga e sempre arredonde os valores para cima, isto é, considere latas cheias.

import math

area = float(input("Área em m²: "))

litros = (area * 1.1) / 6  # já com 10% de folga

# Apenas latas
latas = math.ceil(litros / 18)
print("Apenas latas:", latas, "Preço: R$", latas * 80)

# Apenas galões
galoes = math.ceil(litros / 3.6)
print("Apenas galões:", galoes, "Preço: R$", galoes * 25)

# Mistura
latas_m = int(litros // 18)
galoes_m = math.ceil((litros - latas_m * 18) / 3.6)
print("Mistura:", latas_m, "latas e", galoes_m, "galões","Preço: R$", latas_m * 80 + galoes_m * 25)