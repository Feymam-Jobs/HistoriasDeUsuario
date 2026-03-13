# Historias de usuario:

nombre_producto = input("Por favor, ingresa el nombre del producto: ")
precio_producto = float(input("Por favor, ingresa el precio del producto: "))
cantidad_producto = int(input("Por favor, ingresa la cantidad del producto: "))

total_unidades = cantidad_producto
total_precio = precio_producto * cantidad_producto

print(f"Producto: {nombre_producto}")
print(f"Precio unitario: ${precio_producto:.2f}")
print(f"Cantidad: {cantidad_producto}")
print(f"Total unidades: {total_unidades}")
print(f"Total precio: ${total_precio:.2f}") 

