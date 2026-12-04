import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "docker_tienda")
)

from api import Compra, procesar_compra


def test_compra_sin_descuento():
    compra = Compra(precio=100, descuento=0)
    resultado = procesar_compra(compra)

    assert resultado["subtotal"] == 100
    assert resultado["total"] == 116


def test_compra_con_descuento():
    compra = Compra(precio=200, descuento=10)
    resultado = procesar_compra(compra)

    assert resultado["subtotal"] == 180
    assert resultado["total"] == 208.8


def test_compra_descuento_total():
    compra = Compra(precio=100, descuento=100)
    resultado = procesar_compra(compra)

    assert resultado["subtotal"] == 0
    assert resultado["total"] == 0