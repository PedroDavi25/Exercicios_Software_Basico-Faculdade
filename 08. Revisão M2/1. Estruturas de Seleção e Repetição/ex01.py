positivo = 0
negativo = 0

for i in range(10):
    num = int(input(F"Digite o seu {i+1}º número: "))
    if num < 0:
        negativo +=1 
    else:
        positivo +=1

print(f"Positivos: {positivo}")
print(f"Negativos: {negativo}")