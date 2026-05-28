numeros = []
soma = 0
while True:
    num = float(input("Digite um número: "))
    
    if num == 0:
       break

    numeros.append(num)
    soma = soma + num
    media = soma/len(numeros)

print(f"A soma é {soma}")
print(f"A média é {media}")