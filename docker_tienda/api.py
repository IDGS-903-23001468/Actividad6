from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Compra(BaseModel):
    precio: float
    descuento: float


@app.get("/")
def inicio():
    return {"mensaje": "Bienvenido a la tienda - Version 2"}


@app.post("/compra")
def procesar_compra(compra: Compra):
    subtotal = compra.precio * (1 - compra.descuento / 100)
    total = round(subtotal * 1.16, 2)

    return {
        "subtotal": round(subtotal, 2),
        "total": total
    }