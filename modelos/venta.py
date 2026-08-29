class Venta:
    def __init__(self, usuario_id: str, producto_codigo: str, cantidad: int):
        usuario_id = usuario_id.strip()
        producto_codigo = producto_codigo.strip()

        if not usuario_id:
            raise ValueError("La identificación del usuario no puede estar vacía.")
        if not producto_codigo:
            raise ValueError("El código del producto no puede estar vacío.")
        if cantidad <= 0:
            raise ValueError("La cantidad vendida debe ser mayor que cero.")

        self.usuario_id = usuario_id
        self.producto_codigo = producto_codigo
        self.cantidad = int(cantidad)

    def convertir_a_diccionario(self) -> dict:
        return {
            "usuario_id": self.usuario_id,
            "producto_codigo": self.producto_codigo,
            "cantidad": self.cantidad,
        }

    @classmethod
    def desde_diccionario(cls, datos: dict) -> "Venta":
        return cls(
            usuario_id=datos["usuario_id"],
            producto_codigo=datos["producto_codigo"],
            cantidad=int(datos["cantidad"]),
        )

    def __str__(self) -> str:
        return (
            f"Usuario: {self.usuario_id} | Producto: {self.producto_codigo} | "
            f"Cantidad: {self.cantidad}"
        )
