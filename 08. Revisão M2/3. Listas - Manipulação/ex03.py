numeros = []

for i in range(5):
    num = float(input(f"Digite o {i+1}º valor: "))
    numeros.append(num)

maior = max(numeros)
menor = min(numeros)

print(f"O maior valor é: {maior}")
print(f"O menor valor é: {menor}")