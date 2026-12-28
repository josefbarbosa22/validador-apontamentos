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


hoje = date(2026, 12, 28)
print(validar(date(2026, 12, 27), 100, 100, hoje))
print(validar(date(2026, 12, 29), 90, 100, hoje))
print(validar(date(2028, 12, 27), -92, 70, hoje))
print(validar(date(2026, 12, 28), 75, 100, hoje))