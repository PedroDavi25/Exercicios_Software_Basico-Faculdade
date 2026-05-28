#Exercício 07
escolha = True

while escolha:
    operacoes = int(input("\nDigite qual das quatro operações você deseja realizar: \n(1 - Soma)\n(2 - Subtração)\n(3 - Multiplicação)\n(4 - Divisão)\n(5 - Sair)\n-> "))

    if operacoes == 1:
        num1 = float(input("\nDigite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))

        soma = num1 + num2
        print(f"\nA soma é {soma}")

    elif operacoes == 2:
        num1 = float(input("\nDigite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))

        subtracao = num1 - num2
        print(f"\nA subtração é {subtracao}")

    elif operacoes == 3:
        num1 = float(input("\nDigite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))

        multiplicacao = num1 * num2
        print(f"\nA multiplicação é {multiplicacao}")

    elif operacoes == 4:
        num1 = float(input("\nDigite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))

        if num2 == 0:
            print("\nNão é possível dividir por zero!")
        else:
            divisao = num1 / num2
            print(f"\nA divisão é {divisao}")

    elif operacoes == 5:
        print("\nEncerrando programa...")
        escolha = False

    else:
        print("\nOpção Inválida!\nTente Novamente")