from pathlib import Path
import shutil
import tempfile

from servicios.restaurante import Restaurante

temp_dir = Path(tempfile.mkdtemp())
try:
    r = Restaurante(temp_dir)

    assert r.registrar_usuario("0101", "Matias")
    assert r.registrar_producto("P01", "Hamburguesa", 5.50, 10)

    assert r.vender_producto("P01", "0101", 2)
    assert r.buscar_producto("P01").stock == 8
    assert len(r.consultar_ventas_usuario("0101")) == 1

    assert not r.vender_producto("P01", "0101", 100)
    assert r.buscar_producto("P01").stock == 8
    assert len(r.consultar_ventas_usuario("0101")) == 1

    r2 = Restaurante(temp_dir)
    assert r2.buscar_producto("P01").stock == 8
    assert r2.buscar_usuario("0101") is not None
    assert len(r2.consultar_ventas_usuario("0101")) == 1

    print("PRUEBAS OK")
finally:
    shutil.rmtree(temp_dir, ignore_errors=True)
