# 2) Ler uma temperatura em graus Fahrenheit e apresentá-la convertida em graus Celsius. A fórmula de conversão é C <- ((F - 32) * 5) / 9, sendo F a temperatura em Fahrenheit e C a temperatura em Celsius.

#Entrada de Dados
fahrenheit = float(input("Digite a temperatura em graus Fahrenheit: "))

#Processamento de Dados
celcius = ((fahrenheit - 32)*5)/9

#Saída de Dados
print("A temperatura em graus Fahrenheit convertida para graus Celcius é:", celcius)