numeros = []
par = []
impar = []

while True:
    num = float(input("Digite números até 0 (Digite 0 para sair): "))

    if num > 0:    
        break

    numeros.append(num)

    if num % 2 == 0:
        par.append(num)
    else:
        impar.append(num)

maior_par = max(par)
maior_impar = max(impar)

menor_par = min(par)
menor_impar = min(impar)

print(f"O maior número par é {maior_par}\nO maior número ímpar é {maior_impar}")

print(f"O menor número par é {menor_par}\nO menor número ímpar é {menor_impar}")

print(numeros)