# Exercício 05
numeros = []
par = []
impar = []

for i in range(20):
    num = int(input(f"Digite o {i+1}º número: "))
    numeros.append(num)

    if num % 2 != 0:
        impar.append(num)
    else:
        par.append(num)

#Todos os números
print("\nOs números digitados foram:")
for numero in numeros:
    print(numero, end=" ")

#Números Pares
if len(par) == 0:
    print("\nNão há números pares!")
else:
    print("\nOs números Pares são:")
    for i in par:
        print(i, end=" ")

# Números Ímpares
if len(impar)==0:
    print("\nNão há números ímpares!")
else:
    print("\nOs números Ímpares são:")
    for i in impar:
        print(i, end=" ")