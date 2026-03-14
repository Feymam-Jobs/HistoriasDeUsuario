from productos import productos  # type: ignore
# Historias de usuario:

#nombre_producto = input("Por favor, ingresa el nombre del producto: ")
#precio_producto = float(input("Por favor, ingresa el precio del producto: "))
#cantidad_producto = int(input("Por favor, ingresa la cantidad del producto: "))

#total_unidades = cantidad_producto
#total_precio = precio_producto * cantidad_producto

#print(f"Producto: {nombre_producto}")
#print(f"Precio unitario: ${precio_producto:.2f}")
#print(f"Cantidad: {cantidad_producto}")
#print(f"Total unidades: {total_unidades}")
#print(f"Total precio: ${total_precio:.2f}") 

# Colores ANSI
ROJO = "\033[91m"
VERDE = "\033[92m"
AMARILLO = "\033[93m"
AZUL = "\033[94m"
MAGENTA = "\033[95m"
CIAN = "\033[96m"
BLANCO = "\033[97m"

RESET = "\033[0m"

def main():
    print(VERDE + "----------- BIENVENIDO AL INVENTARIO DE PRODUCTOS -----------" + RESET)

    while True:
     nombre_producto = input(AMARILLO + "Ingrese el nombre del producto: " + RESET)

     if nombre_producto.strip() == "":
        print(ROJO + "El nombre no puede estar vacío." + RESET)

     elif nombre_producto.isdigit():
        print(ROJO + "El nombre no puede ser un número. Por favor, ingrese un nombre para continuar." + RESET)

     else:
          break

    # Precio del producto
    while True:
        try:
            precio = int(input(AZUL + "Ingrese el precio del producto: " + RESET))
            if precio >= 0:
                break
            else:
                print(ROJO + "El precio no puede ser negativo o decimal." + RESET)
        except ValueError:
            print(ROJO + "Entrada inválida. Ingrese un número válido." + RESET)

    # Cantidad del producto
    while True:
        try:
            cantidad = int(input(AMARILLO + "Ingrese la cantidad del producto: " + RESET))
            if cantidad >= 0:
                break
            else:
                print(ROJO + "La cantidad no puede ser negativa." + RESET)
        except ValueError:
            print(ROJO + "Entrada inválida. Ingrese un número entero." + RESET)

    # Cálculo
    costo_total = precio * cantidad

    # Resultados
    print(VERDE + "\n----------- RESUMEN DEL PRODUCTO -----------" + RESET)
    print(f"Producto: {nombre_producto}")
    print(f"Precio: ${precio:.2f}")
    print(f"Cantidad: {cantidad}")
    print(f"Costo total: ${costo_total:.2f}")


if __name__ == "__main__":
    main()
