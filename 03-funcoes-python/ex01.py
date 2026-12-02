# Exercício 01
def exercicio_01(n):
    for i in range (1, n + 1):
        for j in range (i):
            print(i, end = " ")
        print()

exercicio_01(4)