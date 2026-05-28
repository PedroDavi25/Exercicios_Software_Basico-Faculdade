# 22) Faça um programa que peça as 4 notas bimestrais e mostre a média:

#Entrada de Dados
nota1 = float(input("Digite a nota do primeiro bimestre: "))
nota2 = float(input("Digite a nota do segundo bimestre: "))
nota3 = float(input("Digite a nota do terceiro bimestre: "))
nota4 = float(input("Digite a nota do quarto bimestre: "))

#Processamento de Dados
soma = nota1 + nota2 + nota3 + nota4
media = soma/4

#Saída de Dados
print(f"A média final é: {media}")