import sys
from pathlib import Path

from fastapi.testclient import TestClient

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "docker_tienda")
)

from api import app

client = TestClient(app)


# Aceptación 1: el usuario puede consultar el catálogo
def test_usuario_consulta_catalogo():
    respuesta = client.get("/productos")

    assert respuesta.status_code == 200
    assert len(respuesta.json()) >= 3


# Aceptación 2: el usuario puede registrar un producto
def test_usuario_registra_producto():
    producto = {
        "nombre": "Pinzas de electricista",
        "precio": 180
    }

    respuesta = client.post("/productos", json=producto)

    assert respuesta.status_code == 201
    assert respuesta.json()["producto"]["nombre"] == "Pinzas de electricista"


# Aceptación 3: el sistema rechaza precios negativos
def test_rechazar_precio_negativo():
    producto = {
        "nombre": "Producto inválido",
        "precio": -100
    }

    respuesta = client.post("/productos", json=producto)

    assert respuesta.status_code == 422


# Aceptación 4: el sistema rechaza descuentos mayores al 100 %
def test_rechazar_descuento_invalido():
    compra = {
        "precio": 200,
        "descuento": 150
    }

    respuesta = client.post("/compra", json=compra)

    assert respuesta.status_code == 422


# Aceptación 5: el usuario obtiene el total correcto
def test_usuario_obtiene_total():
    compra = {
        "precio": 1000,
        "descuento": 10
    }

    respuesta = client.post("/compra", json=compra)

    assert respuesta.status_code == 200

    datos = respuesta.json()

    assert datos["subtotal"] == 900
    assert datos["iva"] == 144
    assert datos["total"] == 1044


# Aceptación 6: el sistema informa que está disponible
def test_disponibilidad_api():
    respuesta = client.get("/health")

    assert respuesta.status_code == 200
    assert respuesta.json()["status"] == "ok"