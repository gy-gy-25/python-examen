def potencias_base(limite: int, base: int) -> str:

    # Si el límite es menor o igual a 1, no se devuelve nada
    if limite <= 1:
        return None

    resultado = ""  # Cadena vacía para ir acumulando texto
    potencia_actual = 1  # base^0 = 1

    while potencia_actual < limite:  # Se repite mientras 1 < límite
        if resultado != "":
            # Formato: Añade guion antes de poner el siguiente número si hay números en resultado
            resultado += "-"
        resultado += str(potencia_actual)  # Convierte la potencia a texto y la pega a resultado

        potencia_actual *= base  # Multiplica potencia_actual * base para pasar a la siguiente

    return resultado  # Devuelve el resultado

print(potencias_base(100, 3))
print(potencias_base(1000, 2))
print(potencias_base(27, 3))
print(potencias_base(0, 2))