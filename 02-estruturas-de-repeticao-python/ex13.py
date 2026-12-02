#Exercício 13
lista = []
print("Lista de Compras")
while True:
    menu = int(input("\nMenu de opções:\n1) Adicionar item;\n2) Remover item pelo nome;\n3) Listar todos os itens com numeração;\n4) Sair.\n -> "))

    if menu == 1:
        item = input("\nAdicione o item: ").capitalize()
        lista.append(item)
        print("\nItem adicionado na lista.")
    elif menu == 2:
        item = input("\nRemova o item: ").capitalize()
        
        if item in lista:
            lista.remove(item)
            print("\nItem removido da lista.")
        else:
            print("\nNão existe esse item na lista.")
    elif menu == 3:
        if len(lista) == 0:
            print("A lista está vazia.")
        else: 
            for i in range(len(lista)):
                print(f"\n{i+1}º item: {lista[i]}")
    elif menu == 4:
        print("Saindo...")
        break
    else:
        print("Opção Inválida!")