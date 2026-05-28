# 30) Tendo como dados de entrada um arquivo em Gigabytes, construa um algoritmo que faça a conversão para Megabytes e Kilobytes, usando as seguintes fórmulas:
# Para Megabytes: Gigabytes * 1024
# Para Kilobytes: Gigabytes * 1024 * 1024
# Responda o tamanho do arquivo em Megabytes e o tamanho em Kilobytes.

#Entrada de Dados
gb = float(input("Digite o tamanho do arquivo em Gigabytes: "))

#Processamento de Dados
mb = gb * 1024
kb = mb * 1024

#Saída de Dados
print(f"O tamanho do arquivo em Megabytes é {mb} e em Kilobytes é {kb}")