from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(
    title="API Tienda DevOps",
    description="Proyecto final de Gestión del Proceso de Desarrollo",
    version="1.0.0"
)


# Base de datos temporal
productos = {
    1: {"nombre": "Martillo", "precio": 150.0},
    2: {"nombre": "Desarmador", "precio": 80.0},
    3: {"nombre": "Taladro", "precio": 1200.0}
}


# Modelos
class Producto(BaseModel):
    nombre: str = Field(min_length=1)
    precio: float = Field(gt=0)


class Compra(BaseModel):
    precio: float = Field(ge=0)
    descuento: float = Field(ge=0, le=100)


# Inicio
@app.get("/")
def inicio():
    return {
        "mensaje": "Bienvenido a la API Tienda DevOps",
        "version": "1.0.0"
    }


# Estado de la API
@app.get("/health")
def health():
    return {
        "status": "ok",
        "servicio": "tienda-api"
    }


# Version de la API
@app.get("/version")
def version():
    return {
        "version": "1.0.0",
        "ambiente": "desarrollo"
    }


# Consultar productos
@app.get("/productos")
def listar_productos():
    return productos


# Consultar producto por ID
@app.get("/productos/{producto_id}")
def obtener_producto(producto_id: int):

    if producto_id not in productos:
        raise HTTPException(
            status_code=404,
            detail="Producto no encontrado"
        )

    return productos[producto_id]


# Agregar producto
@app.post("/productos", status_code=201)
def agregar_producto(producto: Producto):

    nuevo_id = max(productos.keys(), default=0) + 1

    productos[nuevo_id] = producto.model_dump()

    return {
        "mensaje": "Producto agregado correctamente",
        "id": nuevo_id,
        "producto": productos[nuevo_id]
    }


# Procesar compra
@app.post("/compra")
def procesar_compra(compra: Compra):

    subtotal = compra.precio * (1 - compra.descuento / 100)

    total = round(subtotal * 1.16, 2)

    return {
        "subtotal": round(subtotal, 2),
        "iva": round(total - subtotal, 2),
        "total": total
    }