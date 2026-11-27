"""
Nombre: Jhon Yandun
Programa: Ingeniería de Sistemas - UNAD
Curso: Fundamentos de Programación 606
Fase 5 - Evaluación Final POA
Problema 3: Gestión de reabastecimiento de inventario
"""

# ---------------------------------------------------------
# 1. FUNCIÓN PRINCIPAL DE LÓGICA DE NEGOCIO (REQUISITO)
# ---------------------------------------------------------
def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir de un artículo.
    - Si stock_actual < stock_minimo: retorna (stock_minimo - stock_actual).
    - Si stock_actual >= stock_minimo: retorna 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# ---------------------------------------------------------
# 2. FUNCIONES DE APOYO (CONSULTA Y GESTIÓN)
# ---------------------------------------------------------
def mostrar_inventario(inventario):
    """Muestra la matriz completa con todos sus campos."""
    print("\n" + "=" * 68)
    print("                      INVENTARIO ACTUAL")
    print("=" * 68)
    print(f"{'Código':<10} | {'Artículo':<26} | {'Actual':>8} | {'Mínimo':>8}")
    print("-" * 68)
    for art in inventario:
        print(f"{art[0]:<10} | {art[1]:<26} | {art[2]:>8} | {art[3]:>8}")
    print("=" * 68)


def mostrar_reabastecimiento(inventario):
    """Salida principal requerida: nombre del artículo y cantidad a pedir."""
    print("\n" + "=" * 55)
    print("       INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 55)
    print(f"{'Artículo':<30} | {'Cantidad a pedir':>20}")
    print("-" * 55)
    for art in inventario:
        nombre = art[1]
        cantidad = calcular_cantidad_pedir(art[2], art[3])
        print(f"{nombre:<30} | {cantidad:>14} und.")
    print("=" * 55)


def consultar_articulo(inventario):
    """Permite buscar un artículo por código y ver su estado de pedido."""
    codigo = input("\nIngrese el código del artículo (ej. ART-001): ").strip().upper()
    for art in inventario:
        if art[0].upper() == codigo:
            cantidad = calcular_cantidad_pedir(art[2], art[3])
            print(f"\nArtículo: {art[1]}")
            print(f"Stock actual: {art[2]} | Stock mínimo: {art[3]}")
            print(f"Cantidad exacta a pedir: {cantidad} und.")
            return
    print("\n[!] Artículo no encontrado.")


def actualizar_stock(inventario):
    """Permite modificar el stock actual de un artículo para probar la lógica."""
    codigo = input("\nIngrese el código del artículo a actualizar (ej. ART-002): ").strip().upper()
    for art in inventario:
        if art[0].upper() == codigo:
            try:
                nuevo_stock = int(input(f"Nuevo stock actual para '{art[1]}': "))
                if nuevo_stock < 0:
                    print("[!] El stock no puede ser negativo.")
                    return
                art[2] = nuevo_stock
                print(f"[OK] Stock actualizado. Nueva cantidad a pedir: {calcular_cantidad_pedir(art[2], art[3])} und.")
            except ValueError:
                print("[!] Debe ingresar un número entero válido.")
            return
    print("\n[!] Artículo no encontrado.")


# ---------------------------------------------------------
# 3. MENÚ PRINCIPAL
# ---------------------------------------------------------
def main():
    
    inventario = [
        ["ART-001", "Teclado Mecánico", 4, 10],
        ["ART-002", "Mouse Inalámbrico", 15, 10],
        ["ART-003", "Monitor 24 pulgadas", 5, 5],
        ["ART-004", "Cable UTP Cat 6A (Caja)", 2, 8],
        ["ART-005", "Memoria RAM 16GB", 12, 6]
    ]

    while True:
        print("\n--- SISTEMA DE CONTROL DE INVENTARIO ---")
        print("1. Ver inventario completo")
        print("2. Generar informe de reabastecimiento")
        print("3. Consultar artículo por código")
        print("4. Actualizar stock actual de un artículo")
        print("5. Salir")

        opcion = input("Seleccione una opción (1-5): ").strip()

        if opcion == "1":
            mostrar_inventario(inventario)
        elif opcion == "2":
            mostrar_reabastecimiento(inventario)
        elif opcion == "3":
            consultar_articulo(inventario)
        elif opcion == "4":
            actualizar_stock(inventario)
        elif opcion == "5":
            print("Saliendo del sistema...")
            break
        else:
            print("[!] Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    main()
