#Exercício 14
saldo = 1000.0
historico = []
sessao_ativa = True

while sessao_ativa:
    menu = int(input(f"\nMenu de Opções\n1) Saque\n2) Depósito\n3) Extrato\n4) Sair\n-> "))

    if menu == 1:
        saque = float(input("\nDigite o valor do saque (R$): "))

        if saldo >= saque:
            saldo-=saque
            historico.append(f"Saque realizado: -R${saque}.")
            print("\nSaque realizado com sucesso!")
        else:
            print("\nSaldo Insuficiente!")
    
    elif menu == 2:
         deposito = float(input("\nDigite o valor do depósito (R$): "))

         saldo += deposito
         historico.append(f"\nDepósito realizado: + R${deposito:.2f}.")

         print("\nDepósito realizado com sucesso!")
    elif menu == 3:
        print("\nImprimindo Extrato:")

        if len(historico) == 0:
            print("\nNenhuma transação realizada.")
        else:    
            for i in range(len(historico)):
                print(historico[i])
        print(f"\nSaldo atual: {saldo:.2f}")
    elif menu == 4:
        print("\nSaindo...")
        sessao_ativa = False
    else:
        print("\nValor inválido!")