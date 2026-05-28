# Exercício 09
def inverter(numero):
    negativo = numero < 0
    numero = abs(numero)

    invertido = int(str(numero)[::-1])

    if negativo:
        invertido = -invertido

    return invertido

print(inverter(127))   # 721
print(inverter(450))   # 54
print(inverter(-38))   # -83