from pathlib import Path

from servicios.restaurante import Restaurante


def mostrar_menu() -> None:
    print("\n" + "=" * 52)
    print("           RESTAURANTE APP - MattDev")
    print("=" * 52)
    print("1. Registrar producto")
    print("2. Listar productos")
    print("3. Actualizar producto")
    print("4. Eliminar producto")
    print("5. Registrar usuario")
    print("6. Listar usuarios")
    print("7. Actualizar usuario")
    print("8. Eliminar usuario")
    print("9. Vender producto")
    print("10. Consultar ventas de un usuario")
    print("0. Salir")


def leer_entero(mensaje: str) -> int:
    try:
        return int(input(mensaje))
    except ValueError as error:
        raise ValueError("Debe ingresar un número entero.") from error


def leer_decimal(mensaje: str) -> float:
    try:
        return float(input(mensaje))
    except ValueError as error:
        raise ValueError("Debe ingresar un número válido.") from error


def ejecutar() -> None:
    carpeta_datos = Path(__file__).resolve().parent / "datos"
    restaurante = Restaurante(carpeta_datos)

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        try:
            if opcion == "1":
                codigo = input("Código: ")
                nombre = input("Nombre: ")
                precio = leer_decimal("Precio: ")
                stock = leer_entero("Stock inicial: ")

                if restaurante.registrar_producto(
                    codigo, nombre, precio, stock
                ):
                    print("Producto registrado correctamente.")
                else:
                    print("Ya existe un producto con ese código.")

            elif opcion == "2":
                productos = restaurante.listar_productos()
                if not productos:
                    print("No existen productos registrados.")
                else:
                    print("\n--- PRODUCTOS ---")
                    for producto in productos:
                        print(producto)

            elif opcion == "3":
                codigo = input("Código del producto a actualizar: ")
                nombre = input("Nuevo nombre: ")
                precio = leer_decimal("Nuevo precio: ")
                stock = leer_entero("Nuevo stock: ")

                if restaurante.actualizar_producto(
                    codigo, nombre, precio, stock
                ):
                    print("Producto actualizado correctamente.")
                else:
                    print("Producto no encontrado.")

            elif opcion == "4":
                codigo = input("Código del producto a eliminar: ")
                if restaurante.eliminar_producto(codigo):
                    print("Producto eliminado correctamente.")
                else:
                    print("Producto no encontrado.")

            elif opcion == "5":
                identificacion = input("Identificación: ")
                nombre = input("Nombre del usuario: ")

                if restaurante.registrar_usuario(
                    identificacion, nombre
                ):
                    print("Usuario registrado correctamente.")
                else:
                    print("Ya existe un usuario con esa identificación.")

            elif opcion == "6":
                usuarios = restaurante.listar_usuarios()
                if not usuarios:
                    print("No existen usuarios registrados.")
                else:
                    print("\n--- USUARIOS ---")
                    for usuario in usuarios:
                        print(usuario)

            elif opcion == "7":
                identificacion = input(
                    "Identificación del usuario a actualizar: "
                )
                nombre = input("Nuevo nombre: ")

                if restaurante.actualizar_usuario(
                    identificacion, nombre
                ):
                    print("Usuario actualizado correctamente.")
                else:
                    print("Usuario no encontrado.")

            elif opcion == "8":
                identificacion = input(
                    "Identificación del usuario a eliminar: "
                )
                if restaurante.eliminar_usuario(identificacion):
                    print("Usuario eliminado correctamente.")
                else:
                    print("Usuario no encontrado.")

            elif opcion == "9":
                identificacion = input(
                    "Identificación del usuario: "
                )
                codigo = input("Código del producto: ")
                cantidad = leer_entero("Cantidad a vender: ")

                usuario = restaurante.buscar_usuario(identificacion)
                producto = restaurante.buscar_producto(codigo)

                if usuario is None:
                    print("Venta rechazada: el usuario no existe.")
                elif producto is None:
                    print("Venta rechazada: el producto no existe.")
                elif cantidad <= 0:
                    print(
                        "Venta rechazada: la cantidad debe ser mayor que cero."
                    )
                elif producto.stock < cantidad:
                    print(
                        "Venta rechazada: stock insuficiente. "
                        f"Disponible: {producto.stock}."
                    )
                elif restaurante.vender_producto(
                    codigo, identificacion, cantidad
                ):
                    print("Venta registrada correctamente.")
                    print(
                        f"Stock restante de {producto.nombre}: "
                        f"{producto.stock}"
                    )
                else:
                    print(
                        "La venta no pudo guardarse correctamente."
                    )

            elif opcion == "10":
                identificacion = input(
                    "Identificación del usuario: "
                )

                if restaurante.buscar_usuario(identificacion) is None:
                    print("Usuario no encontrado.")
                    continue

                detalles = restaurante.detalle_ventas_usuario(
                    identificacion
                )
                if not detalles:
                    print("El usuario no registra ventas.")
                else:
                    print("\n--- VENTAS DEL USUARIO ---")
                    for detalle in detalles:
                        print(detalle)

            elif opcion == "0":
                print("Programa finalizado.")
                break

            else:
                print("Opción no válida.")

        except ValueError as error:
            print(f"Error de validación: {error}")
        except PermissionError:
            print(
                "Error de permisos al acceder a los archivos del sistema."
            )


if __name__ == "__main__":
    ejecutar()
