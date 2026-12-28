def validar_quantidade(quantidade):
    if quantidade < 0:
        return "rejeitado", "produção negativa"
    return "aceito", ""


print(validar_quantidade(-5))
print(validar_quantidade(100))