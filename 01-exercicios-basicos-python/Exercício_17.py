# 17) Conversor de Moeda: Crie um programa que leia quanto dinheiro uma pessoa tem na carteira (em R$) e mostre quantos dólares ela pode comprar. (Considere US$ 1,00 = R$5,00)

#Entrada de Dados
carteira = float(input("Quantos reais você tem na carteira?: "))

#Processamento de Dados
dolares = (carteira/5)*1

#Saída de Dados
print("Você pode comprar",dolares, "dólares")