def recibo_salarial(salario_hora: float, horas_trabajadas: int, es_domingo: bool) -> str:

    # Si el parámetro es_domingo es True, la tarifa base se duplica
    if es_domingo:
        tarifa_base = salario_hora * 2
    else:
        tarifa_base = salario_hora

    # Las primeras 8 horas se pagan a salario_normal
    if horas_trabajadas > 8:
        horas_normales = 8
        horas_extra = horas_trabajadas - 8
    else:
        horas_normales = horas_trabajadas
        horas_extra = 0

    # Si las horas trabajadas superan las 8, las horas extras se pagan con un 50% de recargo
    tarifa_extra = tarifa_base * 1.5

    total = (horas_normales * tarifa_base) + (horas_extra * tarifa_extra)

    return f"Horas trabajadas: {horas_trabajadas} | Tarifa base: {tarifa_base:.2f} | Total: {total:.2f}"

print(recibo_salarial(10.0, 8, False))
print(recibo_salarial(10.0, 10, False))
print(recibo_salarial(12.5, 9, True))