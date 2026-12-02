# 32) Faça um programa que pergunte quanto você ganha por hora e o número de horas trabalhadas no mês. Calcule e mostre o total do seu salário no referido mês, sabendo-se que são descontados 11% para o Imposto de Renda, 8% para o INSS e 5% para o sindicato, faça um programa que nos dê: salário bruto, quanto pagou ao INSS, quanto pagou ao sindicato, o salário líquido, calcule os descontos e o salário líquido.

#Entrada de Dados
valor_hora = float(input("Digite o quanto você recebe por hora: "))
horas_trabalhadas = float(input("Digite quantas horas você trabalha no mês: "))

#Processamento de Dados
salario = valor_hora*horas_trabalhadas
ir = salario*0.11
inss = salario*0.08
sindicato = salario*0.05

total_descontos = ir + inss + sindicato
salario_liquido = salario - total_descontos

#Saída de Dados
print(f"O Salário Bruto é igual a R${salario}. Desse salário, será descontado o Imposto de Renda no valor de R${ir}, o INSS no valor de R${inss} e o sindicato no valor de R${sindicato}. Após esses descontos, o Salário Líquido será R${salario_liquido}.")