def validar_nombre(nombre):
    if nombre.strip() == "":
        return False
    return True


def validar_stock(stock_str):
    if not stock_str.isdigit():
        return False

    stock = int(stock_str)

    if stock < 0:
        return False

    return True


def validar_precio(precio_str):
    try:
        precio = float(precio_str)

        if precio <= 0:
            return False

        return True

    except ValueError:
        return False


#========== MENU ==========
def mostrar_menu():
    print("\n========== MENU PRINCIPAL ==========")
    print("1. Agregar producto")
    print("2. Buscar producto")
    print("3. Eliminar producto")
    print("4. Actualizar disponibilidad")
    print("5. Mostrar productos")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    opcion = input("Seleccione una opcion (1-6): ")

    if opcion in ["1", "2", "3", "4", "5", "6"]:
        return int(opcion)
    else:
        print("Opcion invalida, intente nuevamente.")
        return 0


#OPCIONES
def agregar_producto(lista_productos):
    nombre = input("Ingrese el nombre del producto: ")
    stock_raw = input("Ingrese el stock del producto: ")
    precio_raw = input("Ingrese el precio del producto: ")

    es_valido = True

    if not validar_nombre(nombre):
        print(
            "Error: El nombre no puede estar vacio ni ser solo espacios en blanco"
        )
        es_valido = False

    if not validar_stock(stock_raw):
        print("Error: Debe ser un numero mayor o igual que 0")
        es_valido = False

    if not validar_precio(precio_raw):
        print("Error: Debe ser un numero decimal mayor que 0")
        es_valido = False

    if es_valido:
        nuevo_producto = {
            "nombre": nombre.strip(),
            "stock": int(stock_raw),
            "precio": float(precio_raw),
            "disponible": False
        }

        lista_productos.append(nuevo_producto)

        print(
            f"Producto '{nuevo_producto['nombre']}' registrado exitosamente. "
        )
    else:
        print(
            "No se pudo registrar el producto debido a errores en los datos ingresados"
        )


def buscar_producto(lista_productos, nombre_buscar):
    for i in range(len(lista_productos)):
        if lista_productos[i]["nombre"] == nombre_buscar:
            return i

    return -1


def eliminar_producto(lista_productos):
    nombre_eliminar = input(
        "Ingrese el nombre del producto que desea eliminar: "
    )

    posicion = buscar_producto(lista_productos, nombre_eliminar)

    if posicion != -1:
        lista_productos.pop(posicion)
        print(f"El producto '{nombre_eliminar}' ha sido eliminado.")
    else:
        print(
            f"El producto '{nombre_eliminar}' no se encuentra registrado."
        )


def actualizar_disponibilidad(lista_productos):
    for producto in lista_productos:
        if producto["stock"] > 0:
            producto["disponible"] = True
        else:
            producto["disponible"] = False


def mostrar_productos(lista_productos):
    actualizar_disponibilidad(lista_productos)

    print("\n=== LISTA DE PRODUCTOS ===")

    if not lista_productos:
        print("No hay productos registrados en el sistema")
        return

    for producto in lista_productos:
        estado = "DISPONIBLE" if producto["disponible"] else "SIN STOCK"

        print(f"Nombre: {producto['nombre']}")
        print(f"Stock: {producto['stock']}")
        print(f"Precio: {producto['precio']}")
        print(f"Estado: {estado}")
        print("================================")


def main():

    productos = []

    while True:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            agregar_producto(productos)

        elif opcion == 2:
            actualizar_disponibilidad(productos)

            nombre_b = input("Ingrese el nombre del producto a buscar: ")

            pos = buscar_producto(productos, nombre_b)

            if pos != -1:
                prod = productos[pos]

                estado = (
                    "DISPONIBLE"
                    if prod["disponible"]
                    else "SIN STOCK"
                )

                print(f"\n[Producto Encontrado en posicion {pos}]")
                print(f"Nombre: {prod['nombre']}")
                print(f"Stock: {prod['stock']}")
                print(f"Precio: {prod['precio']}")
                print(f"Estado: {estado}")

            else:
                print("Mensaje: Producto no encontrado.")

        elif opcion == 3:
            eliminar_producto(productos)

        elif opcion == 4:
            actualizar_disponibilidad(productos)
            print(
                "Disponibilidad de todos los productos actualizada con exito."
            )

        elif opcion == 5:
            mostrar_productos(productos)

        elif opcion == 6:
            print('\n"Gracias por usar el sistema. Vuelva Pronto"')
            break


if __name__ == "__main__":
    main()