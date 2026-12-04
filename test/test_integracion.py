import sys
from pathlib import Path

from fastapi.testclient import TestClient

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "docker_tienda")
)

from api import app

client = TestClient(app)


def test_consultar_productos():
    respuesta = client.get("/productos")

    assert respuesta.status_code == 200

    productos = respuesta.json()

    assert isinstance(productos, dict)
    assert "1" in productos


def test_registrar_producto():
    nuevo_producto = {
        "nombre": "Llave inglesa",
        "precio": 250.0
    }

    respuesta = client.post(
        "/productos",
        json=nuevo_producto
    )

    assert respuesta.status_code == 201

    datos = respuesta.json()

    assert datos["mensaje"] == "Producto agregado correctamente"
    assert datos["producto"]["nombre"] == "Llave inglesa"
    assert datos["producto"]["precio"] == 250.0


def test_procesar_compra():
    compra = {
        "precio": 200,
        "descuento": 10
    }

    respuesta = client.post(
        "/compra",
        json=compra
    )

    assert respuesta.status_code == 200

    datos = respuesta.json()

    assert datos["subtotal"] == 180
    assert datos["iva"] == 28.8
    assert datos["total"] == 208.8