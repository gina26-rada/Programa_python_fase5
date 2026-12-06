# Nombre del estudiante: John Carlos Guzman Vegas
# Grupo: 213022_159
# Programa: Ingenieria Industrial
# Codigo Fuente: UNAD


# PROGRAMA: PROMOCION DEL MENU DE UN RESTAURANTE

# 1. MATRIZ DEL MENU
# Cada producto contiene: nombre, categoria y precio base.

menu = [
    ["Bandeja paisa", "Platos fuertes", 32000],
    ["Arroz con pollo", "Platos fuertes", 28000],
    ["Hamburguesa", "Comidas rapidas", 22000],
    ["Limonada natural", "Bebidas", 8000],
    ["Pizza personal", "Comidas rapidas", 30000],
    ["Filete de pescado", "Platos fuertes", 45000]
]

# 2. CONSTANTES DE LA PROMOCION

CATEGORIA_OBJETIVO = "Platos fuertes"
DESCUENTO = 0.15
UMBRAL = 25000


# 3. FUNCION PARA VALIDAR EL PRECIO

def validar_precio(precio):
    if isinstance(precio, (int, float)) and precio >= 0:
        return True
    else:
        return False


# 4. FUNCION PARA CALCULAR EL PRECIO FINAL

def calcular_precio_final(categoria, precio_base):

    if not validar_precio(precio_base):
        return None

    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL:
        descuento = precio_base * DESCUENTO
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base

    return precio_final


# 5. PROCEDIMIENTO PARA MOSTRAR LOS RESULTADOS

def mostrar_menu():

    print("==============================================")
    print("       PROMOCION DEL MENU DEL RESTAURANTE")
    print("==============================================")
    print("Categoria promocional:", CATEGORIA_OBJETIVO)
    print("Descuento aplicado: 15%")
    print("Precio mayor a: $", UMBRAL)
    print("----------------------------------------------")

    for producto in menu:

        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(categoria, precio_base)

        if precio_final is None:
            print("Error: precio no valido para", nombre)
        else:
            print("Producto:", nombre)
            print("Precio base: $", format(precio_base, ",.0f"))
            print("Precio final: $", format(precio_final, ",.0f"))
            print("----------------------------------------------")


# 6. EJECUCION DEL PROGRAMA

mostrar_menu()
