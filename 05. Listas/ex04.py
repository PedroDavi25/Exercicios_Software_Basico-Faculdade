# Exercício 04
caracteres = []
consoantes = []

for i in range(10):
    letra = input(f"Digite o {i+1}º caractere: ").lower()
    caracteres.append(letra)

    if letra.isalpha() and letra not in "aeiou":
        consoantes.append(letra)

print(f"No total, foram lidas {len(consoantes)} consoantes")

print("Consoantes lidas: ")
for letra in consoantes:
    print(letra, end=" ")