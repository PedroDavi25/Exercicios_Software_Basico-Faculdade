#Exercício 10
unidades = 100


while True:
    entrada = input("\n O que você deseja?\n Adicionar - 'a'\n Remover - 'r'\n Encerrar - 'sair'\n -> ")

    if entrada == 'a':
        dados = int(input("\nDigite a quantidade de unidades que deseja adicionar: "))
        unidades += dados
        print(f"\nEstoque atual: {unidades} unidades.")
    elif entrada == 'r':
        dados = int(input("\nDigite a quantidade de unidades que deseja remover: "))
        if dados > unidades:
            print("\nO estoque não pode estar negativo! Não foi possível remover.\nTente Novamente!")
        else:
            unidades -= dados
            print(f"\nEstoque atual: {unidades} unidades.")
    elif entrada == 'sair':
        print(f"\nSaíndo...\nEstoque atual: {unidades} unidades.")
        break
    else:
        print("\nPedido Inválido!")