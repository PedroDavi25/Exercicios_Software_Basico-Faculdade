# Exercício 13
def moldura(linhas, colunas):
    # Ajuste manual dos limites
    if linhas < 1:
        linhas = 1
    elif linhas > 20:
        linhas = 20

    if colunas < 1:
        colunas = 1
    elif colunas > 20:
        colunas = 20

    print("+" + "-" * colunas + "+")

    for _ in range(linhas):
        print("|" + " " * colunas + "|")

    print("+" + "-" * colunas + "+")


moldura(3, 5)