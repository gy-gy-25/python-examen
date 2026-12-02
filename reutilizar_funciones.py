# Crea una función línea(longitud: int, carácter: str) -> str
# - Que devuelva una cadena repitiendo un carácter una longitud de veces.

def linea(longitud: int, caracter: str) -> str:
    # Si la longitud es 0 o negativa, devolvemos texto vacío
    if longitud <= 0:
        return ""
    return caracter * longitud

# Crea otra función recuadro(ancho: int, texto: str) -> str
# - Que devuelva un recuadro de 3 líneas usando línea
def recuadro(ancho: int, texto: str) -> str:
    # Reutilizamos la función línea para el borde superior e inferior
    borde = linea(ancho, "#")
    medio = "# " + texto + " #"

    # Unimos las 3 líneas separadas por un salto de línea
    return borde + "\n" + medio + "\n" + borde

print(recuadro(10, "OK"))