# 6) Efetuar o cálculo e apresentar o valor de uma prestação de um bem em atraso, utilizando a fórmula PRESTAÇÃO= VALOR+ (VALOR* (TAXA/100) * TEMPO).

#Entrada de Dados
valor = float(input("Digite o valor da sua prestação: "))
taxa = float(input("Digite a taxa de juros(%): "))
tempo = float(input("Digite o tempo de atrasdo(em meses): "))

#Processamento de Dados
prestacao = valor + (valor *(taxa/100)*tempo)

#Saída de Dados
print("O valor da prestação atrasada será: ", prestacao, "reais")