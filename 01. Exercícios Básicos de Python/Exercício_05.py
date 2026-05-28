# 5) Efetuar o cálculo da quantidade de litros de combustível gasta em uma viagem, utilizando um automóvel que faz 12 quilômetros por litro. Para obter o cálculo, o usuário deve fornecer o tempo gasto (variável TEMPO) e a velocidade média (variável VELOCIDADE) durante a viagem. Desta forma, será possível obter a distância percorrida com a fórmula DISTÂNCIA = TEMPO *VELOCIDADE. A partir do valor da distância, basta calcular a quantidade de litros de combustível utilizada na viagem com a fórmula LITROS_USADOS = DISTÂNCIA/ 12. O programa deve apresentar os valores da velocidade média, tempo gasto na viagem, a distância percorrida e a quantidade de litros utilizada na viagem.

#Entrada de Dados
tempo = float(input("Qual foi o tempo total da viagem (em horas)? -> "))
velocidade = float(input("Qual foi a velocidade média durante a viagem? -> "))

#Processamento de Dados
distancia = tempo * velocidade
litros_usados = distancia/12

#Saída de Dados
print(f"O automóvel faz 12 quilômetros por litro. Durante a viagem, percorreu um total de {distancia} km em {tempo} horas, em uma velocidade média de {velocidade} km/h. Foi utilizado um total de {litros_usados} litros.")