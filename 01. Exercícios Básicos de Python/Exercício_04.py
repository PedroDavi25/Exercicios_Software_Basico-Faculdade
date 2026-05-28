# 4 Efetuar o cálculo da quantidade de litros de combustível gasta em uma viagem, utilizando um automóvel que faz 12 quilômetros por litro. Para obter o cálculo, o usuário deve fornecer o tempo gasto (variável TEMPO) e a velocidade média (variável VELOCIDADE) durante a viagem. Desta forma, será possível obter a distância percorrida com a fórmula DISTÂNCIA <- TEMPO * VELOCIDADE. A partir do valor da distância, basta calcular a quantidade de litros de combustível utilizada na viagem com a fórmula LITROS_USADOS <- DISTÂNCIA/ 12. O programa deve apresentar os valores da velocidade média, tempo gasto na viagem, a distância percorrida e a  quantidade de litros utilizada na viagem.

#Entrada de Dados
tempo = float(input("Digite o tempo gasto durante a viagem (em horas): "))
velocidade = float(input("Digite a velocidade média durante a viagem (em km/h): "))

#Processamento de Dados
distancia = tempo * velocidade
litros_usados = distancia/12

#Saída de Dados
print("O seu carro faz 12 quilômetros por litro!")
print("A velocidade média durante a viagem foi de:", velocidade, "km/h")
print("O tempo gasto da viagem foi de:", tempo, "horas")
print("A distância percorrida foi de:", distancia, "km")
print("Durante a viagem, foi utilizados um total de", litros_usados, "litros")