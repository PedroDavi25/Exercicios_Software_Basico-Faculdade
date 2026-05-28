# 12) Conversor de Medidas: Crie um programa que receba um valor em metros e o exiba convertido em centímetros e milímetros.

#Entrada de Dados
valor_metros = float(input("Digite um valor em metros: "))

#Processamento de Dados
centimetros = valor_metros * 100
milimetros = valor_metros * 1000

#Saída de Dados
print("O valor em metros convertido em centímetros é:", centimetros, "cm")
print("O valor em metros convertido em milímetros é:", milimetros, "mm")