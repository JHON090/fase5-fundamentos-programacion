
#Nombre: Jhon Yandun
#Programa: Ingenieria de Sistemas - UNAD
#Curso: Fundamentos de Programacion 606
#Fase 5 - Evaluacion Final POA
#Problema 3: Gestion de reabastecimiento de inventario


# ---------------------------------------------------------
# 1. FUNCION PRINCIPAL DE LOGICA DE NEGOCIO (REQUISITO)
# ---------------------------------------------------------
def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir de un articulo.
    - Si stock_actual < stock_minimo: retorna (stock_minimo - stock_actual).
    - Si stock_actual >= stock_minimo: retorna 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# ---------------------------------------------------------
# 2. FUNCIONES DE APOYO (CONSULTA Y GESTION)
# ---------------------------------------------------------
def mostrar_inventario(inventario):
    """Muestra la matriz completa con todos sus campos."""
    print("\n" + "=" * 68)
    print("                      INVENTARIO ACTUAL")
    print("=" * 68)
    print(f"{'Codigo':<10} | {'Articulo':<26} | {'Actual':>8} | {'Minimo':>8}")
    print("-" * 68)
    for art in inventario:
        print(f"{art[0]:<10} | {art[1]:<26} | {art[2]:>8} | {art[3]:>8}")
    print("=" * 68)


def mostrar_reabastecimiento(inventario):
    """Salida principal requerida: nombre del articulo y cantidad a pedir."""
    print("\n" + "=" * 55)
    print("       INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 55)
    print(f"{'Articulo':<30} | {'Cantidad a pedir':>20}")
    print("-" * 55)
    for art in inventario:
        nombre = art[1]
        cantidad = calcular_cantidad_pedir(art[2], art[3])
        print(f"{nombre:<30} | {cantidad:>14} und.")
    print("=" * 55)


def consultar_articulo(inventario):
    """Permite buscar un articulo por codigo y ver su estado de pedido."""
    codigo = input("\nIngrese el codigo del articulo (ej. ART-001): ").strip().upper()
    for art in inventario:
        if art[0].upper() == codigo:
            cantidad = calcular_cantidad_pedir(art[2], art[3])
            print(f"\nArticulo: {art[1]}")
            print(f"Stock actual: {art[2]} | Stock minimo: {art[3]}")
            print(f"Cantidad exacta a pedir: {cantidad} und.")
            return
    print("\n[!] Articulo no encontrado.")


def actualizar_stock(inventario):
    """Permite modificar el stock actual de un articulo para probar la logica."""
    codigo = input("\nIngrese el codigo del articulo a actualizar (ej. ART-002): ").strip().upper()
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
                print("[!] Debe ingresar un numero entero valido.")
            return
    print("\n[!] Articulo no encontrado.")


# ---------------------------------------------------------
# 3. MENU PRINCIPAL
# ---------------------------------------------------------
def main():
    
    inventario = [
        ["ART-001", "Teclado Mecanico", 4, 10],
        ["ART-002", "Mouse Inalambrico", 15, 10],
        ["ART-003", "Monitor 24 pulgadas", 5, 5],
        ["ART-004", "Cable UTP Cat 6A (Caja)", 2, 8],
        ["ART-005", "Memoria RAM 16GB", 12, 6]
    ]

    while True:
        print("\n--- SISTEMA DE CONTROL DE INVENTARIO ---")
        print("1. Ver inventario completo")
        print("2. Generar informe de reabastecimiento")
        print("3. Consultar articulo por codigo")
        print("4. Actualizar stock actual de un articulo")
        print("5. Salir")

        opcion = input("Seleccione una opcion (1-5): ").strip()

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
            print("[!] Opcion no valida. Intente de nuevo.")


if __name__ == "__main__":
    main()
