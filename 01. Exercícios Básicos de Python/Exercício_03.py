# 3) Calcular e apresentar o valor do volume de uma lata de óleo, utilizando a fórmula VOLUME <- 3.14159 *Ri 2 * ALTURA.

# Entrada de Dados

altura = float(input("Digite a altura da lata de óleo: "))
largura = float(input("Digite a largura da lata de óleo: "))

# Considerando que o usuário não sabe o que é o raio da cirncuferência, considere a largura da lata o seu diâmetro. Ao final, será necessário dividir a largura por 2 para saber o raio

# Processamento de Dados
raio = largura/2
pi = 3.14159

volume = pi*(raio**2)*altura

#Saída de Dados
print("O volume da lata de óleo é de:", volume)
