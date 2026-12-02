# Crea una función filtrar_etiquetas(etiquetas: list[str]) -> list[str]
# - Que reciba una lista de etiquetas (por ejemplo, palabras o códigos)

def filtrar_etiquetas(etiquetas: list[str]) -> list[str]:
    # Lista vacía para guardar los resultados válidos
    limpias = []

    # Recorremos la lista etiquetas una por una
    for e in etiquetas:
        # - Que no sea una etiqueta vacía
        # - Y que NO empiece por el carácter "#"
        if e != "" and not e.startswith("#"):
            # Añadir la etiqueta en minúsculas si cumple los requisitos
            limpias.append(e.lower())

    # Devolver la lista de etiquetas limpias
    return limpias

print(filtrar_etiquetas(["Python", "#borrador", "", "LISTAS", "For"]))
print(filtrar_etiquetas(["", "#test", "  ", "DAM"]))