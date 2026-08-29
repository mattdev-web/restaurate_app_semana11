import json
from pathlib import Path
from typing import Callable, TypeVar

T = TypeVar("T")


class ArchivoServicio:
    def __init__(self, carpeta_datos: str | Path):
        self.carpeta_datos = Path(carpeta_datos)
        self.carpeta_datos.mkdir(parents=True, exist_ok=True)

    def _ruta(self, nombre_archivo: str) -> Path:
        return self.carpeta_datos / nombre_archivo

    def cargar_coleccion(
        self,
        nombre_archivo: str,
        constructor: Callable[[dict], T],
    ) -> list[T]:
        ruta = self._ruta(nombre_archivo)

        try:
            with open(ruta, "r", encoding="utf-8") as archivo:
                datos = json.load(archivo)

            if not isinstance(datos, list):
                raise ValueError(
                    f"El contenido de {nombre_archivo} debe ser una lista JSON."
                )

            objetos: list[T] = []
            for registro in datos:
                try:
                    objetos.append(constructor(registro))
                except KeyError as error:
                    print(
                        f"Registro omitido en {nombre_archivo}: "
                        f"falta la clave {error}."
                    )
                except (ValueError, TypeError) as error:
                    print(
                        f"Registro inválido omitido en {nombre_archivo}: {error}"
                    )
            return objetos

        except FileNotFoundError:
            # Si el archivo todavía no existe, se inicia con una colección vacía.
            self.guardar_coleccion(nombre_archivo, [])
            return []
        except json.JSONDecodeError as error:
            print(
                f"JSON inválido en {nombre_archivo}. "
                f"Se iniciará con una colección vacía. Detalle: {error}"
            )
            return []
        except PermissionError:
            print(f"Sin permisos para leer {ruta}.")
            return []
        except ValueError as error:
            print(error)
            return []

    def guardar_coleccion(
        self,
        nombre_archivo: str,
        objetos: list,
    ) -> bool:
        ruta = self._ruta(nombre_archivo)

        try:
            datos = [objeto.convertir_a_diccionario() for objeto in objetos]
            with open(ruta, "w", encoding="utf-8") as archivo:
                json.dump(datos, archivo, indent=4, ensure_ascii=False)
            return True
        except PermissionError:
            print(f"Sin permisos para escribir en {ruta}.")
            return False
        except (TypeError, ValueError) as error:
            print(f"No se pudo guardar {nombre_archivo}: {error}")
            return False
