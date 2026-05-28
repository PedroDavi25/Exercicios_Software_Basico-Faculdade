numeros = (3, 13, 23, 33, 43)
num = 0

for i in numeros:
    while i > 0:
        if i % 10 == 3:
            num += 1
        i = i // 10

print(f"Quantidade de 3: {num}")