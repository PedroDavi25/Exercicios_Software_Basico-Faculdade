# 26) Faça um programa que pergunte quanto você ganha por hora e o número de horas trabalhadas no mês. Calcule e mostre o total do seu salário no referido mês.

#Entrada de Dados
ganha_hora = float(input("Digite o valor do quanto você ganha por hora: "))
horas_trabalhadas = float(input("Digite o número das horas trabalhadas por mês: "))

#Processamento de Dados
salario = ganha_hora*horas_trabalhadas

#Saída de Dados
print(f"Ao final do mês o seu salário será {salario}")