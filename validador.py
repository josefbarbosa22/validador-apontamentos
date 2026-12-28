import csv
from datetime import date


def validar(data, quantidade, meta, hoje):
    motivos = []

    if data > hoje:
        motivos.append("data futura")
    if quantidade < 0:
        motivos.append("produção negativa")

    if motivos:
        return "rejeitado", "; ".join(motivos)

    if meta == 0:
        if quantidade > 0:
            return "alerta", "produção com meta zero"
        return "aceito", ""

    desvio = abs(quantidade - meta) / meta * 100

    if desvio >= 25:
        return "alerta", "desvio de 25% ou mais da meta"
    return "aceito", ""


def main():
    hoje = date.today()
    totais = {"aceito": 0, "alerta": 0, "rejeitado": 0}

    with open("apontamentos.csv", encoding="utf-8") as arquivo:
        for linha in csv.DictReader(arquivo):
            data = date.fromisoformat(linha["data"])
            quantidade = int(linha["quantidade"])
            meta = int(linha["meta"])

            status, motivo = validar(data, quantidade, meta, hoje)
            totais[status] += 1
            print(linha["maquina"], status, motivo)

    print(totais)


if __name__ == "__main__":
    main()