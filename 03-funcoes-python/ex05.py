# Exercício 05
def soma_imposto(taxa_imposto, custo):
    return custo + (custo*taxa_imposto/100)

print(soma_imposto(10, 100))