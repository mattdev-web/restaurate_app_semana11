# restaurante_app – Semana 11

## Estudiante

**Nombre completo:** JHAIR MATIAS RIOFRIO RIOS

## Descripción

Este proyecto corresponde a la Semana 11 de Programación Orientada a Objetos.
Es una evolución de `restaurante_app` y aplica colecciones de objetos,
relaciones entre clases y persistencia JSON.

El sistema permite administrar productos y usuarios, registrar ventas,
controlar el stock y consultar las ventas realizadas por un usuario.

## Estructura

```text
restaurante_app/
├── datos/
│   ├── productos.json
│   ├── usuarios.json
│   └── ventas.json
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── usuario.py
│   └── venta.py
├── servicios/
│   ├── __init__.py
│   ├── archivo_servicio.py
│   └── restaurante.py
└── main.py
```

## Responsabilidad de los componentes

- `Producto`: representa un producto del restaurante y conserva código,
  nombre, precio y stock.
- `Usuario`: representa a la persona registrada que puede realizar compras.
- `Venta`: relaciona la identificación del usuario, el código del producto y
  la cantidad vendida.
- `Restaurante`: administra las colecciones de objetos y contiene las reglas
  de negocio, búsquedas, ventas y consultas.
- `ArchivoServicio`: centraliza la lectura y escritura de archivos JSON.
- `main.py`: coordina el menú por consola y solicita datos mediante `input()`.

## Funcionamiento del stock

Cada producto posee un atributo `stock`.

Antes de registrar una venta se valida:

1. que el usuario exista;
2. que el producto exista;
3. que la cantidad sea mayor que cero;
4. que exista stock suficiente.

El stock disminuye únicamente cuando todas las validaciones son correctas.
El método `Producto.vender()` evita que el stock quede en valores negativos.

## Relación Usuario – Producto mediante Venta

Una venta se representa con un objeto `Venta` que contiene:

- `usuario_id`;
- `producto_codigo`;
- `cantidad`.

La operación `vender_producto()` busca los objetos relacionados, valida la
operación, crea una instancia de `Venta`, la agrega a la colección de ventas
y disminuye el stock del producto.

## Uso de colecciones

El sistema mantiene:

- `list[Producto]`;
- `list[Usuario]`;
- `list[Venta]`.

Para consultar las ventas de un usuario se recorre la colección de objetos
`Venta`, se compara `venta.usuario_id` con la identificación solicitada y se
construye una lista filtrada. Los modelos no son reemplazados por
diccionarios.

## Persistencia JSON

Se utilizan tres archivos:

- `datos/productos.json`;
- `datos/usuarios.json`;
- `datos/ventas.json`.

Los objetos se convierten a diccionarios únicamente para ser serializados
mediante `json.dump()`. Al iniciar el programa se usa `json.load()` y los
diccionarios se convierten nuevamente en objetos válidos.

Después de registrar, actualizar o eliminar productos se actualiza
`productos.json`.

Después de registrar, actualizar o eliminar usuarios se actualiza
`usuarios.json`.

Después de una venta válida se actualizan `ventas.json` y `productos.json`.

## Excepciones controladas

El proyecto controla de forma específica:

- `FileNotFoundError`;
- `json.JSONDecodeError`;
- `PermissionError`;
- `KeyError`;
- `ValueError`;
- `TypeError` en datos inválidos recuperados desde JSON.

No se utiliza `except: pass`.

## Ejecución

Desde la carpeta `restaurante_app`:

```bash
python main.py
```

## Pruebas realizadas

### Prueba 1 – Venta válida

1. Registrar un usuario.
2. Registrar un producto con stock 10.
3. Vender 2 unidades.
4. Confirmar que la venta sea aceptada.
5. Confirmar que el stock cambie de 10 a 8.
6. Revisar `ventas.json`.
7. Revisar `productos.json`.

### Prueba 2 – Stock insuficiente

1. Intentar vender una cantidad mayor al stock disponible.
2. Confirmar que la venta sea rechazada.
3. Confirmar que no se agregue una nueva venta.
4. Confirmar que el stock no cambie.

### Prueba 3 – Persistencia

1. Registrar usuario, producto y venta.
2. Cerrar completamente el programa.
3. Ejecutar nuevamente `main.py`.
4. Listar productos y usuarios.
5. Consultar las ventas del usuario.
6. Confirmar que los datos fueron recuperados desde JSON.

## Entrega

Antes de enviar el enlace en el EVA se debe comprobar que el repositorio de
GitHub sea **nuevo, público, completo y accesible**.
