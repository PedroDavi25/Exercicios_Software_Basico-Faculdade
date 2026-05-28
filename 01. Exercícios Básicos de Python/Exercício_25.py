# 25) Faça um programa que calcule a área de um quadrado, em seguida mostre o dobro desta área para o usuário.

#Entrada de Dados
lado1 = float(input("Digite o tamanho de um lado do quadrado: "))
lado2 = float(input("Digite o tamanho do outro lado do quadrado: "))

#Processamento de Dados
area = lado1*lado2
dobro = area*2

#Saída de Dados
print(f"O dobro da área do quadrado é {dobro}")