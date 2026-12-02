#Exercício 12
continuar = 's'

while continuar == 's':
    numero = int(input("Digite um número inteiro: "))

    if numero <= 1:
        print("Não é número primo.")
    else:
        primo = True
    
    for i in range(2, numero):
        if numero % i == 0:
            primo = False
            break

    if primo:
        print("É primo.")
    else:
        print("Não é primo.")

    continuar = input("Deseja verificar outro número? (s/n): ").lower()

print("Programa encerrado.")