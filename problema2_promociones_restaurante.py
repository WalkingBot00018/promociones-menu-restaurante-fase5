"""
Fase 5 - Evaluacion Final POA
Problema 2: Aplicacion de promociones a productos de un restaurante

Regla:
- Se aplica un descuento del 15 % si el producto pertenece a la
  categoria objetivo y su precio base es mayor que el umbral.
- En cualquier otro caso se conserva el precio base.
"""

# Matriz de productos: [nombre, categoria, precio_base]
menu = [
    ["Hamburguesa especial", "Platos especiales", 32000],
    ["Pizza familiar", "Platos especiales", 45000],
    ["Ensalada cesar", "Ensaladas", 18000],
    ["Limonada natural", "Bebidas", 9000],
    ["Parrillada mixta", "Platos especiales", 58000],
    ["Brownie con helado", "Postres", 16000]
]

# Constantes de la promocion
CATEGORIA_OBJETIVO = "Platos especiales"
UMBRAL_PRECIO = 25000
PORCENTAJE_DESCUENTO = 0.15


def calcular_precio_final(producto, categoria_objetivo, umbral, descuento):
    """Calcula el precio final de un producto segun las reglas de promocion."""
    nombre, categoria, precio_base = producto

    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base * (1 - descuento)
    else:
        precio_final = precio_base

    return precio_final


def generar_informe(productos):
    """Recorre el menu y muestra el precio base y el precio final."""
    print("\n========== PROMOCION DEL RESTAURANTE ==========")
    print(f"Categoria con descuento: {CATEGORIA_OBJETIVO}")
    print(f"Precio base debe ser mayor a: ${UMBRAL_PRECIO:,.0f}")
    print(f"Descuento aplicado: {PORCENTAJE_DESCUENTO * 100:.0f}%")
    print("-" * 76)
    print(f"{'PRODUCTO':25} {'CATEGORIA':20} {'PRECIO BASE':14} {'PRECIO FINAL':14}")
    print("-" * 76)

    for producto in productos:
        nombre, categoria, precio_base = producto
        precio_final = calcular_precio_final(
            producto,
            CATEGORIA_OBJETIVO,
            UMBRAL_PRECIO,
            PORCENTAJE_DESCUENTO
        )

        print(
            f"{nombre:25} {categoria:20} "
            f"${precio_base:>12,.0f} ${precio_final:>12,.0f}"
        )

    print("-" * 76)
    print("Proceso finalizado.")


def main():
    """Funcion principal del programa."""
    generar_informe(menu)


if __name__ == "__main__":
    main()
