class Usuario:
    def __init__(self, identificacion: str, nombre: str):
        identificacion = identificacion.strip()
        nombre = nombre.strip()

        if not identificacion:
            raise ValueError("La identificación no puede estar vacía.")
        if not nombre:
            raise ValueError("El nombre no puede estar vacío.")

        self.identificacion = identificacion
        self.nombre = nombre

    def convertir_a_diccionario(self) -> dict:
        return {
            "identificacion": self.identificacion,
            "nombre": self.nombre,
        }

    @classmethod
    def desde_diccionario(cls, datos: dict) -> "Usuario":
        return cls(
            identificacion=datos["identificacion"],
            nombre=datos["nombre"],
        )

    def __str__(self) -> str:
        return f"Identificación: {self.identificacion} | Nombre: {self.nombre}"
