import sys
from pathlib import Path

from fastapi.testclient import TestClient

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "docker_tienda")
)

from api import app

client = TestClient(app)


# Prueba 1: verificar que la API funciona
def test_inicio_sistema():
    respuesta = client.get("/")

    assert respuesta.status_code == 200
    assert respuesta.json()["version"] == "1.0.0"


# Prueba 2: verificar el estado del sistema
def test_estado_sistema():
    respuesta = client.get("/health")

    assert respuesta.status_code == 200
    assert respuesta.json()["status"] == "ok"


# Prueba 3: consultar productos
def test_consulta_productos_sistema():
    respuesta = client.get("/productos")

    assert respuesta.status_code == 200
    assert len(respuesta.json()) >= 3


# Prueba 4: registrar y consultar un producto
def test_registro_y_consulta_producto():
    producto = {
        "nombre": "Martillo profesional",
        "precio": 350.0
    }

    registro = client.post(
        "/productos",
        json=producto
    )

    assert registro.status_code == 201

    producto_id = registro.json()["id"]

    consulta = client.get(f"/productos/{producto_id}")

    assert consulta.status_code == 200
    assert consulta.json()["nombre"] == "Martillo profesional"
    assert consulta.json()["precio"] == 350.0


# Prueba 5: producto inexistente
def test_producto_no_encontrado():
    respuesta = client.get("/productos/999999")

    assert respuesta.status_code == 404


# Prueba 6: procesar compra
def test_compra_sistema():
    compra = {
        "precio": 500,
        "descuento": 20
    }

    respuesta = client.post(
        "/compra",
        json=compra
    )

    assert respuesta.status_code == 200

    datos = respuesta.json()

    assert datos["subtotal"] == 400
    assert datos["total"] == 464