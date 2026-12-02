# Exercício 02
def exercicio_02(n):
    for i in range (1, n + 1):
        for j in range (1, i+1):
            print(j, end = " ")
        print()

exercicio_02(4)