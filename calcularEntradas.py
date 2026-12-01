# Crea una función que calcule el coste de unas entradas de cine/evento:
# def calcular_entrada(precio_base: float, entradas: int, es_vip: bool) -> str:

# Condiciones:
# - Si compras más de 4 entradas, las que superen 4 tienen un 20% de descuento.
# - Si es_vip es True, el precio base se multiplica por 1.5 desde la primera entrada.
# - Devuelve un f-string con este formato exacto: "Entradas: [N] | Precio: [P]€ | Total: [T]€"

def calcular_entrada(precio_base: float, entradas: int, es_vip: bool) -> str:
    # 1. Ajustamos el precio base si es entrada VIP
    if es_vip:
        precio_actual = precio_base * 1.5
    else:
        precio_actual = precio_base
        
    # 2. Separamos las primeras 4 entradas de las adicionales
    if entradas > 4:
        entradas_normales = 4
        entradas_descuento = entradas - 4
    else:
        entradas_normales = entradas
        entradas_descuento = 0
        
    # 3. Calculamos el precio con descuento
    precio_descuento = precio_actual * 0.8  # 20% de descuento
    total = (entradas_normales * precio_actual) + (entradas_descuento * precio_descuento)
    
    # 4. Devolvemos el f-string con el formato requerido
    return f"Entradas: {entradas} | Precio: {precio_actual:.2f}€ | Total: {total:.2f}€"

print(calcular_entrada(10.0, 6, False))
print(calcular_entrada(10.0, 8, False))
print(calcular_entrada(10.0, 10, False))
print(calcular_entrada(12.5, 9, True))