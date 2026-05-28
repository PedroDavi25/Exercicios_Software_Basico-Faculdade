# Exercício 11
def data_extenso(data):
    meses = [
        "janeiro", "fevereiro", "março", "abril",
        "maio", "junho", "julho", "agosto",
        "setembro", "outubro", "novembro", "dezembro"
    ]

    dia, mes, ano = data.split("/")

    mes = int(mes)

    return f"{int(dia)} de {meses[mes - 1]} de {ano}"

print(data_extenso("10/03/2024"))