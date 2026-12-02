numeros = []
par = []

while True:
    num = float(input("Digite um número: "))
    
    if num == -1:
        break
    else:
        
        numeros.append(num)

        if num % 2 == 0:
            par.append(num)
    
if len(par) == 0:
    print("Não houve números pares!")
else:
    print(f"Os números pares foram: {par}")