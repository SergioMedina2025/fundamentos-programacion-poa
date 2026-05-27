# =====================================================================
# Curso: Fundamentos de Programación (Código: 213022)
# Fase 5 - Evaluación Final POA
# Problema 2: Gestión de Precios y Promociones de Menú de Restaurante
# Estudiante: Sergio Daniel Medina Becerra
# =====================================================================

def calcular_precio_final(categoria_producto, precio_base, categoria_objetivo, umbral_precio):
    """
    Módulo para calcular el precio final de un producto aplicando la lógica de negocio.
    Aplica 15% de descuento si la categoría coincide y el precio supera el umbral.
    """
    # Verificamos si cumple ambas condiciones de la promoción [Anexo 4 - source 126]
    if categoria_producto.lower() == categoria_objetivo.lower() and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        # Se mantiene el precio base si no cumple condiciones [Anexo 4 - source 127]
        precio_final = precio_base
        
    return precio_final


def ejecutar_sistema_menu():
    print("==================================================")
    print("   SISTEMA DE GESTIÓN DE PROMOCIONES - MENÚ       ")
    print("==================================================\n")
    
    # Matriz con 6 productos de diversas categorías [Anexo 4 - source 123]
    # Estructura: [Nombre del Producto, Categoría, Precio Base] [Anexo 4 - source 120]
    menu_restaurante = [
        ["Hamburguesa Especial", "Comida Rapida", 25000],
        ["Papas Fritas Medianas", "Comida Rapida", 8000],
        ["Lasaña de Carne", "Pastas", 32000],
        ["Espagueti Carbonara", "Pastas", 28000],
        ["Limonada Cerezada", "Bebidas", 9500],
        ["Jugo Natural de Maracuyá", "Bebidas", 7000]
    ]
    
    # Captura de los parámetros de la promoción
    print("Configuración de la Promoción Objetivo:")
    categoria_objetivo = input("Ingrese la categoría a aplicar promoción (ej. Pastas, Bebidas, Comida Rapida): ").strip()
    
    try:
        umbral_precio = float(input("Ingrese el umbral de precio base (ej. 15000): "))
    except ValueError:
        print("Error: El valor del umbral debe ser un número válido. Se asignará 0 por defecto.")
        umbral_precio = 0.0

    print("\n==================================================")
    print("               INFORME DE PRECIOS                 ")
    print("==================================================")
    print(f"Promoción: 15% OFF en '{categoria_objetivo}' con Precio Base > ${umbral_precio:,.2f}\n")
    print(f"{'Producto':<28} | {'Categoría':<15} | {'Precio Base':<12} | {'Precio Final':<12}")
    print("-" * 75)
    
    # Recorrer la matriz aplicando el módulo de cálculo [Anexo 4 - source 124]
    for producto in menu_restaurante:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]
        
        # Llamado a la función requerida
        precio_final = calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral_precio)
        
        # Salida del informe requerido [Anexo 4 - source 128]
        print(f"{nombre:<28} | {categoria:<15} | ${precio_base:<11,.2f} | ${precio_final:<11,.2f}")
        
    print("=" * 75)


# Bloque principal para ejecutar el programa
if __name__ == "__main__":
    ejecutar_sistema_menu()