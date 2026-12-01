# Crea una función que genere todos los múltiplos positivos de paso (empezando por paso)
# que sean estrictamente menores que limite, unidos por un guion medio (-).

# Restricciones:
# - No usar listas ni bucles for.
# - Si no hay ningún múltiplo válido (por ejemplo, limjite <= paso o paso <= 0), devuelve "".

def multiplos_menores(limite:int, paso: int) -> str:
    # 1. Comprobamos si no hay múltiplos positivos menores que el limite
    if paso <= 0 or limite <= paso:
        return ""
    
    # 2. Inicializamos la cadena de salida y el primer múltiplo
    resultado = ""
    actual = paso
    
    # 3. Usamos un bucle while para generar los múltiplos
    while actual < limite:
        # Si ya hay algún número en resultado, añadimos el separador "-"
        if resultado != "":
            resultado = resultado + "-"
        
        # Convertimos el número a texto y lo concatenamos
        resultado = resultado + str(actual)
        
        # Avanzamos al siguiente múltiplo
        actual = actual + paso
    
    return resultado

print(multiplos_menores(10, 2))  # "2-4-6-8"
print(multiplos_menores(15, 3))  # "3-6-9-12"