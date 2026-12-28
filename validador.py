def validar(quantidade, meta):
    if quantidade < 0:
        return "rejeitado", "produção negativa"

    if meta == 0:
        if quantidade > 0:
            return "alerta", "produção com meta zero"
        return "aceito", ""

    desvio = abs(quantidade - meta) / meta * 100

    if desvio >= 25:
        return "alerta", "desvio de 25% ou mais da meta"
    return "aceito", ""


print(validar(-5, 100))
print(validar(76, 100))
print(validar(75, 100))
print(validar(125, 100))
print(validar(0, 0))
print(validar(10, 0))