# 📦 Inventario de Productos en Python (Inventario.py)

## Descripción

Este programa en Python permite registrar un producto ingresando primeramente:

- Nombre del producto
- Precio
- Cantidad disponible

El sistema valida los datos ingresados y calcula el **costo total del producto**.

---

## Objetivo

Aplicar fundamentos de programación en Python como:

- Entrada de datos (`input`)
- Uso de variables
- Estructuras de control (`while`)
- Manejo de errores (`try / except`)
- Operaciones matemáticas
- Salida de datos en consola

---

## Funcionamiento del programa

1. El usuario ingresa el **nombre del producto**.
2. El sistema solicita el **precio del producto**.
3. Se valida que el precio sea un número válido y no negativo.
4. El sistema solicita la **cantidad del producto**.
5. Se valida que la cantidad sea un número entero y no negativo.
6. El programa calcula el **costo total**.

---

## Código del programa

```python
def main():
    print("----------- BIENVENIDO AL INVENTARIO DE PRODUCTOS -----------")

    nombre_producto = input("Ingrese el nombre del producto: ")

    while True:
        try:
            precio = float(input("Ingrese el precio del producto: "))
            if precio >= 0:
                break
            else:
                print("El precio no puede ser negativo.")
        except ValueError:
            print("Entrada inválida.")

    while True:
        try:
            cantidad = int(input("Ingrese la cantidad del producto: "))
            if cantidad >= 0:
                break
            else:
                print("La cantidad no puede ser negativa.")
        except ValueError:
            print("Entrada inválida.")

    costo_total = precio * cantidad

    print("\n----------- RESUMEN -----------")
    print(f"Producto: {nombre_producto}")
    print(f"Precio: ${precio:.2f}")
    print(f"Cantidad: {cantidad}")
    print(f"Costo total: ${costo_total:.2f}")

if __name__ == "__main__":
    main()
