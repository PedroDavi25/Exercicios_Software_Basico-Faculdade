# Exercício 07
def valor_pagamento(valor, dias):
    if dias == 0:
        return valor
    else:
        multa = valor * 0.03
        juros = valor * 0.001 * dias
        return valor + multa + juros


total_pago = 0
quantidade = 0

while True:
    valor = float(input("Valor da prestação: "))

    if valor == 0:
        break

    dias = int(input("Dias em atraso: "))

    pagamento = valor_pagamento(valor, dias)

    print(f"Valor a pagar: {pagamento:.2f}")

    total_pago += pagamento
    quantidade += 1


print("\n--- Relatório do dia ---")
print(f"Quantidade de prestações: {quantidade}")
print(f"Total pago: {total_pago:.2f}")