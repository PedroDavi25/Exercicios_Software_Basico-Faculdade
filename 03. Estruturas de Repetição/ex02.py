#Exercício 02
n = int(input("Digite o valor de N: "))
r = float(input("Digite o valor de r: "))

i = 0
soma = 0

print(f"S_{n} = ", end=" ")

while i <= n:
    termo = r**i
    soma+=termo

    if i < n:
        print(termo, end=" + ")
    else:
        print(termo, end=" = ")
    
    i += 1

print(soma)