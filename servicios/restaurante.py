from pathlib import Path

from modelos.producto import Producto
from modelos.usuario import Usuario
from modelos.venta import Venta
from servicios.archivo_servicio import ArchivoServicio


class Restaurante:
    def __init__(self, carpeta_datos: str | Path):
        self._archivo = ArchivoServicio(carpeta_datos)

        self._productos: list[Producto] = self._archivo.cargar_coleccion(
            "productos.json", Producto.desde_diccionario
        )
        self._usuarios: list[Usuario] = self._archivo.cargar_coleccion(
            "usuarios.json", Usuario.desde_diccionario
        )
        self._ventas: list[Venta] = self._archivo.cargar_coleccion(
            "ventas.json", Venta.desde_diccionario
        )

    # ---------------- PRODUCTOS ----------------
    def listar_productos(self) -> list[Producto]:
        return list(self._productos)

    def buscar_producto(self, codigo: str) -> Producto | None:
        for producto in self._productos:
            if producto.codigo == codigo.strip():
                return producto
        return None

    def registrar_producto(
        self,
        codigo: str,
        nombre: str,
        precio: float,
        stock: int,
    ) -> bool:
        if self.buscar_producto(codigo) is not None:
            return False

        producto = Producto(codigo, nombre, precio, stock)
        self._productos.append(producto)
        self._guardar_productos()
        return True

    def actualizar_producto(
        self,
        codigo: str,
        nombre: str,
        precio: float,
        stock: int,
    ) -> bool:
        producto = self.buscar_producto(codigo)
        if producto is None:
            return False

        if not nombre.strip():
            raise ValueError("El nombre del producto no puede estar vacío.")
        if precio < 0:
            raise ValueError("El precio no puede ser negativo.")
        if stock < 0:
            raise ValueError("El stock no puede ser negativo.")

        producto.nombre = nombre.strip()
        producto.precio = float(precio)
        producto.stock = int(stock)
        self._guardar_productos()
        return True

    def eliminar_producto(self, codigo: str) -> bool:
        producto = self.buscar_producto(codigo)
        if producto is None:
            return False

        self._productos.remove(producto)
        self._guardar_productos()
        return True

    # ---------------- USUARIOS ----------------
    def listar_usuarios(self) -> list[Usuario]:
        return list(self._usuarios)

    def buscar_usuario(self, identificacion: str) -> Usuario | None:
        for usuario in self._usuarios:
            if usuario.identificacion == identificacion.strip():
                return usuario
        return None

    def registrar_usuario(self, identificacion: str, nombre: str) -> bool:
        if self.buscar_usuario(identificacion) is not None:
            return False

        usuario = Usuario(identificacion, nombre)
        self._usuarios.append(usuario)
        self._guardar_usuarios()
        return True

    def actualizar_usuario(self, identificacion: str, nombre: str) -> bool:
        usuario = self.buscar_usuario(identificacion)
        if usuario is None:
            return False
        if not nombre.strip():
            raise ValueError("El nombre del usuario no puede estar vacío.")

        usuario.nombre = nombre.strip()
        self._guardar_usuarios()
        return True

    def eliminar_usuario(self, identificacion: str) -> bool:
        usuario = self.buscar_usuario(identificacion)
        if usuario is None:
            return False

        self._usuarios.remove(usuario)
        self._guardar_usuarios()
        return True

    # ---------------- VENTAS ----------------
    def vender_producto(
        self,
        codigo_producto: str,
        identificacion_usuario: str,
        cantidad: int,
    ) -> bool:
        usuario = self.buscar_usuario(identificacion_usuario)
        producto = self.buscar_producto(codigo_producto)

        if usuario is None or producto is None:
            return False

        if cantidad <= 0 or producto.stock < cantidad:
            return False

        # Primero se valida todo. Solo después se modifica el estado.
        venta = Venta(
            usuario_id=usuario.identificacion,
            producto_codigo=producto.codigo,
            cantidad=cantidad,
        )

        producto.vender(cantidad)
        self._ventas.append(venta)

        # Una venta modifica ventas y stock del producto.
        ventas_guardadas = self._guardar_ventas()
        productos_guardados = self._guardar_productos()

        if ventas_guardadas and productos_guardados:
            return True

        # Si existiera un problema de escritura, se revierte el estado en memoria.
        self._ventas.remove(venta)
        producto.stock += cantidad
        return False

    def consultar_ventas_usuario(
        self,
        identificacion_usuario: str,
    ) -> list[Venta]:
        ventas_usuario: list[Venta] = []

        for venta in self._ventas:
            if venta.usuario_id == identificacion_usuario.strip():
                ventas_usuario.append(venta)

        return ventas_usuario

    def detalle_ventas_usuario(
        self,
        identificacion_usuario: str,
    ) -> list[str]:
        detalles: list[str] = []

        for venta in self.consultar_ventas_usuario(identificacion_usuario):
            producto = self.buscar_producto(venta.producto_codigo)
            nombre_producto = (
                producto.nombre if producto is not None else "Producto no disponible"
            )
            detalles.append(
                f"Código: {venta.producto_codigo} | "
                f"Producto: {nombre_producto} | "
                f"Cantidad: {venta.cantidad}"
            )

        return detalles

    # ---------------- PERSISTENCIA ----------------
    def _guardar_productos(self) -> bool:
        return self._archivo.guardar_coleccion(
            "productos.json", self._productos
        )

    def _guardar_usuarios(self) -> bool:
        return self._archivo.guardar_coleccion(
            "usuarios.json", self._usuarios
        )

    def _guardar_ventas(self) -> bool:
        return self._archivo.guardar_coleccion(
            "ventas.json", self._ventas
        )
