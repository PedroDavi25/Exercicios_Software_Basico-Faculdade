# Exercício 06
def conversao(hora, minuto):
    if hora == 0:
        return 12, minuto, 'A'
    elif hora < 12:
        return hora, minuto, 'A'
    elif hora == 12:
        return 12, minuto, 'p'
    else:
        return hora - 12, minuto, 'p'

def horario(h, m, periodo):
    print(f"{h}:{m:02d} {'A.M.' if periodo == 'A' else 'P.M.'}")

while True:
    h = int(input("Hora (0-23): "))
    m = int(input("Minuto: "))
    
    h12, m12, p = conversao(h, m)
    horario(h12, m12, p)
    
    repetir = input("Continuar? (s/n): ")
    if repetir.lower() != 's':
        break