# Exercício 20
def calculadora_desconto(valor, porcentagem):
    valor_final = valor - (valor * porcentagem/100)
    print(f"O valor final é R${valor_final}")

calculadora_desconto(100, 30)