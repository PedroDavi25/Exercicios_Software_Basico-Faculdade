# 8) Ler quatro valores numéricos inteiros e apresentar o resultado das adições e das multiplicações utilizando o mesmo raciocínio aplicado quando do uso de propriedades distributivas para a máxima combinação possível entre as quatro variáveis. Não é para calcular a propriedade distributiva,apenas para usar a sua forma de combinação. Considerando a leitura de valores para asvariáveis A, B, C e D, devem ser feitas seis adições e seis multiplicações, ou seja, deve ser combinadaa variável A com a variável B, a variável A com a variável C, a variável A com a variável D.Depois é necessário combinar a variável B com a variável C e a variável B com a variável D e,por fim, a variável C será combinada com a variável D.

#Entrada de Dados
a = int(input("Digite um valor inteiro A: "))
b = int(input("Digite um valor inteiro B: "))
c = int(input("Digite um valor inteiro C: "))
d = int(input("Digite um valor inteiro D: "))

#Processamento de Dados
soma1 = a+b
soma2 = a+c
soma3 = a+d
soma4 = b+c
soma5 = b+d
soma6 = c+d

multi1 = a*b
multi2 = a*c
multi3 = a*d
multi4 = b*c
multi5 = b*d
multi6 = c*d

#Saída de Dados
print("O resultado da ADIÇÃO será:")
print("A + B = ", soma1)
print("A + C = ", soma2)
print("A + D = ", soma3)
print("B + C = ", soma4)
print("B + D = ", soma5)
print("C + D = ", soma6)
print("O resultado da MULTIPLICAÇÃO será:")
print("A X B = ", multi1)
print("A X C = ", multi2)
print("A X D = ", multi3)
print("B X C = ", multi4)
print("B X D = ", multi5)
print("C X D = ", multi6)