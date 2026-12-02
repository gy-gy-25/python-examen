def extraer_datos(trama: str) -> str:
    inicio = trama.find("[")  # Busca el primer [
    fin = trama.rfind("]") # Busca el último ]

    # Si no hay [, no hay ] o el [ aparece después o en el mismo sitio que ] se devuelve inválido
    if inicio == -1 or fin == -1 or inicio >= fin:
        return "TRAMA INVÁLIDA"

    # Extrae el contenido de la cadena después del [ hasta antes del ] (slicing)
    contenido = trama[inicio + 1 : fin]

    # Si dentro del contenido de la cadena existe "ERROR", el sensor falla
    if "ERROR" in contenido:
        return "SENSOR FALLIDO"

    # Se devuelve el contenido del slicing
    return contenido

print(extraer_datos("basura[secreto]masbasura"))
print(extraer_datos("start[a]b[c]end"))
print(extraer_datos("info[data_ERROR_01]end"))
print(extraer_datos("texto_sin_inicio]"))