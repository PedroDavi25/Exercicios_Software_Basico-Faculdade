# Exercício 10
def rolar_dados():
    d1 = int(input("Digite o valor do dado 1 (1-6): "))
    d2 = int(input("Digite o valor do dado 2 (1-6): "))
    return d1 + d2


def jogo_craps():
    soma = rolar_dados()
    print(f"Primeira jogada: {soma}")

    # Primeira rodada
    if soma in (7, 11):
        print("Você ganhou! (natural)")
    elif soma in (2, 3, 12):
        print("Você perdeu! (craps)")
    else:
        ponto = soma
        print(f"Seu ponto é: {ponto}")

        # Continua jogando
        while True:
            soma = rolar_dados()
            print(f"Você rolou: {soma}")

            if soma == ponto:
                print("Você ganhou!")
                break
            elif soma == 7:
                print("Você perdeu!")
                break


# Executar
jogo_craps()