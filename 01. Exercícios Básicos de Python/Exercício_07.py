# 7) Ler dois valores para as variáveis A e B e efetuar a troca dos valores de forma que a variável A passe a possuir o valor da variável B e a variável B passe a possuir o valor da variável A. Apresentaros valores após a efetivação do processamento da troca.

#Entrada de Dados
a = float(input("Digite o primeiro valor: "))
b = float(input("Digite o segundo valor: "))

#Processamento de Dados
variavel = a
a = b
b = variavel

#Saída de Dados
print("Vamos trocar os valores!")
print("O primeiro valor será:", a)
print("O segundo valor será:", b)