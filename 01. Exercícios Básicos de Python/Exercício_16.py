# 16) Reajuste Salarial: Leia o salário de um funcionário e calcule o novo valor com 15% de desconto.

#Entrada de Dados
salario = float(input("Digite o seu salário atual: "))

#Processamento de Dados
salario_atual = salario - (salario*15/100)

#Saída de Dados
print("O seu salário atualizado é de:", salario_atual)