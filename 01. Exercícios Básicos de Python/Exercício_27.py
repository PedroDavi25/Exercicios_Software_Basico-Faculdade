# 27) Faça um programa que peça a temperatura em graus Fahrenheit, transforme e mostre a temperatura em graus Celsius.

#Entrada de Dados
tempF = float(input("Digite a temperatura em graus Fahrenheit: "))

#Processamento de Dados
tempC = ((tempF-32) * 5)/9

#Saída de Dados
print(f"A temperatura em graus Celsius é {tempC}")