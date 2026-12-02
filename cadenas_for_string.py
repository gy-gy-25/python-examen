# Crea una función resumen_productos(nombres: list[str], precios: list[float]) -> str
# - Que reciba dos listas del mismo tamaño (nombres y precios)
# - Que devuelva un resumen línea por línea (separado por \n)

def resumen_productos(nombres: list[str], precios: list[float]) -> str:
    # Comprobar que la lista nombres no esté vacía
    if len(nombres) == 0:
        return "No hay productos"

    # Crear una lista nueva para guardar cada línea formateada
    lineas = []

    #
    for i in range(len(nombres)):
        numero = i + 1
        nombre_mayus = nombres[i].upper()
        precio = precios[i]
        linea_texto = f"{numero}. {nombre_mayus} -> {precio:.2f} €"
        lineas.append(linea_texto)

    return "\n".join(lineas)

print(resumen_productos(["pan", "leche"], [1.2, 0.95]))
print(resumen_productos([], []))