# Crea una función contar_aprobados(notas: list[float]) -> str
# - Que reciba una lista de notas

def contador_aprobados(notas: list[float]) -> str:
    # Si la longitud = 0, se devuelve nada para evitar ZeroDivisionError
    if len(notas) == 0:
        return "Sin notas"

    # Inicializar variables
    aprobados = 0
    suspensos = 0
    suma = 0.0

    # Recorrer cada elemento de la lista notas uno a uno
    for n in notas:
        suma += n  # Sumamos la nota actual al acumulado total

        # Si la nota aprueba
        if n >= 5.0:
            aprobados += 1
        # Si la nota suspende
        else:
            suspensos += 1

    # Calculamos la media
    media = suma / len(notas)

    # Devolvemos el formato f-string
    return f"Aprobados: {aprobados} | Suspensos: {suspensos} | Media: {media:.2f}"

print(contador_aprobados([7.5, 4.0, 5.0, 8.2]))