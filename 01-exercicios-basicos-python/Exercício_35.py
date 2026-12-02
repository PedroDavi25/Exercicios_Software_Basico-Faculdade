# 35) Faça um programa que peça o tamanho de um arquivo para download (em MB) e a velocidade de um link de Internet (em Mbps), calcule e informe o tempo aproximado de download do arquivo usando este link (em minutos).

#Entrada de Dados
mb = float(input("Digite o tamanho do arquivo para download (em MB): "))
mbps = float(input("Digite a velocidade de um link de Internet (em Mbps): "))

#Processamento de Dados
velocidade_mb = mbps/8
segundos = mb/velocidade_mb
download = segundos/60

#Saída de Dados
print(f"O tempo aproximado para o dowload é {download} minutos.")