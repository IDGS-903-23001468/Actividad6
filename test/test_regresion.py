import sys
from pathlib import Path

from fastapi.testclient import TestClient

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "docker_tienda")
)

from api import app

client = TestClient(app)


# Regresión 1: compra sin descuento
def test_compra_sin_descuento():
    respuesta = client.post(
        "/compra",
        json={"precio": 100, "descuento": 0}
    )

    assert respuesta.status_code == 200
    assert respuesta.json()["total"] == 116


# Regresión 2: compra con descuento
def test_compra_con_descuento():
    respuesta = client.post(
        "/compra",
        json={"precio": 200, "descuento": 10}
    )

    assert respuesta.status_code == 200
    assert respuesta.json()["total"] == 208.8


# Regresión 3: descuento del 100 %
def test_descuento_completo():
    respuesta = client.post(
        "/compra",
        json={"precio": 500, "descuento": 100}
    )

    assert respuesta.status_code == 200
    assert respuesta.json()["total"] == 0


# Regresión 4: consultar producto existente
def test_producto_existente():
    respuesta = client.get("/productos/1")

    assert respuesta.status_code == 200
    assert respuesta.json()["nombre"] == "Martillo"


# Regresión 5: producto inexistente
def test_producto_inexistente():
    respuesta = client.get("/productos/999999")

    assert respuesta.status_code == 404


# Regresión 6: descuento negativo
def test_descuento_negativo():
    respuesta = client.post(
        "/compra",
        json={"precio": 100, "descuento": -10}
    )

    assert respuesta.status_code == 422


# Regresión 7: precio negativo
def test_precio_negativo():
    respuesta = client.post(
        "/compra",
        json={"precio": -100, "descuento": 10}
    )

    assert respuesta.status_code == 422


# Regresión 8: verificar versión de la API
def test_version_api():
    respuesta = client.get("/version")

    assert respuesta.status_code == 200
    assert respuesta.json()["version"] == "1.0.0"