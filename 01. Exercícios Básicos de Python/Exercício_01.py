# 1) Ler uma temperatura em graus Celsius e apresentá-la convertida em graus Fahrenheit. A fórmula de conversão é F <- (9 * C + 160) / 5, sendo F a temperatura em Fahrenheit e C a temperatura  em Celsius.

#Entrada de Dados
celcius = float(input("Digite a temperatura em graus Celsius: "))

#Processamento de Dados
fahrenheit = (9 * celcius + 160)/5

#Saída de Dados
print("A temperatura em graus Celcius convertida em graus Fahrenheit é:", fahrenheit)