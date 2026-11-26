"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022_475)
Fase 5 - Evaluación Final POA
Problema 2: Promociones en el menú de un restaurante
"""

# ---------------------------------------------------------------
# Parámetros de la promoción (definidos previamente)
# ---------------------------------------------------------------
CATEGORIA_OBJETIVO = "Plato fuerte"
UMBRAL_PRECIO = 20000        # el precio base debe ser MAYOR a este valor
PORCENTAJE_DESCUENTO = 0.15 # 15 %

# ---------------------------------------------------------------
# Matriz del menú: [Nombre del producto, Categoría, Precio base]
# ---------------------------------------------------------------
menú = [
    ["Bandeja paisa",          "Plato fuerte", 32000],
    ["Sancocho de gallina",  "Plato fuerte", 28000],
    ["Pechuga a la plancha", "Plato fuerte", 18000],
    ["patacones dulces",      "Entrada",      15000],
    ["Limonada de coco",     "Bebida",        9000],
    ["Tres leches",               "Postre",       12000],
    ["Jugo natural",              "Bebida",        7000],
]

# ---------------------------------------------------------------
# Módulo (función): calcula el precio final de un producto
# ---------------------------------------------------------------
def calcular_precio_final (categoria, precio_base, categoria_objetivo, umbral):
    """
    Aplica 15 % de descuento si el producto pertenece a la categoría
    objetivo Y su precio base es mayor al umbral. En otro caso,
    mantiene el precio base.
    """
    if categoria == categoria_objetivo and precio_base > umbral:
        return precio_base * (1 - PORCENTAJE_DESCUENTO)
    return precio_base

# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------
def main ():
    print ("=" * 62)
    print ("        MENÚ DEL RESTAURANTE - PROMOCIÓN APLICADA")
    print ("=" * 62)
    print (f"Categoría objetivo: {CATEGORIA_OBJETIVO}")
    print (f"Umbral de precio:   ${UMBRAL_PRECIO:,.0f}")
    print (f"Descuento:  {PORCENTAJE_DESCUENTO * 100:.0f} %")
    print ("-" * 62)
    print(f"{'Producto':<24} {'Precio base':>14} {'Precio final':>16}")
    print ("-" * 62)

    for fila in menú:
        nombre = fila [0]
        categoria = fila [1]
        precio_base = fila [2]

        precio_final = calcular_precio_final (
            categoria, precio_base, CATEGORIA_OBJETIVO, UMBRAL_PRECIO
        )

        marca = " *" if precio_final < precio_base else ""
        print(f"{nombre:<24} ${precio_base:>12,.0f} ${precio_final:>14,.0f} {marca}")

    print ("-" * 62)
    print ("* Producto con promoción del 15 % aplicada")

if __name__ == "__main__":
    main ()
