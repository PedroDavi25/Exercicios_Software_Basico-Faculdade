# Exercício 12
def embaralhar(palavra):
    palavra = palavra.lower()
    letras = list(palavra)

    esquerda = 0
    direita = len(letras) - 1

    while esquerda < direita:
        letras[esquerda], letras[direita] = letras[direita], letras[esquerda]
        esquerda += 1
        direita -= 1

    return ''.join(letras)

print(embaralhar("python"))  # nohtyp