from fastapi import FastAPI, HTTPException

# OpenTelemetry - Monitoreo de trazas
from opentelemetry import trace
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import (
    ConsoleSpanExporter,
    SimpleSpanProcessor,
)
from pydantic import BaseModel, Field

# =====================================================
# CONFIGURACION GENERAL
# =====================================================

VERSION = "1.0.0"

app = FastAPI(
    title="API Tienda DevOps",
    description="Proyecto final de Gestión del Proceso de Desarrollo",
    version=VERSION,
)


# =====================================================
# CONFIGURACION DE OPENTELEMETRY
# =====================================================

# Crear proveedor de trazas
provider = TracerProvider()

# Mostrar trazas en la consola
provider.add_span_processor(
    SimpleSpanProcessor(
        ConsoleSpanExporter()
    )
)

# Registrar proveedor
trace.set_tracer_provider(provider)

# Instrumentar FastAPI
FastAPIInstrumentor.instrument_app(
    app,
    tracer_provider=provider,
)

# Crear trazador
tracer = trace.get_tracer(__name__)


# =====================================================
# MODELOS DE DATOS
# =====================================================

class Producto(BaseModel):
    nombre: str = Field(min_length=1)
    precio: float = Field(gt=0)


class Compra(BaseModel):
    precio: float = Field(ge=0)
    descuento: float = Field(ge=0, le=100)


# =====================================================
# BASE DE DATOS SIMULADA
# =====================================================

productos = {
    1: {
        "nombre": "Martillo",
        "precio": 150.0
    },
    2: {
        "nombre": "Desarmador",
        "precio": 80.0
    },
    3: {
        "nombre": "Taladro",
        "precio": 1200.0
    }
}


# =====================================================
# ENDPOINT 1 - INICIO
# =====================================================

@app.get("/")
def inicio():

    with tracer.start_as_current_span("inicio_api"):

        return {
            "mensaje": "Bienvenido a la API Tienda DevOps",
            "version": VERSION
        }


# =====================================================
# ENDPOINT 2 - ESTADO DE SALUD
# =====================================================

@app.get("/health")
def health():

    with tracer.start_as_current_span("verificar_salud"):

        return {
            "status": "ok",
            "servicio": "tienda-api"
        }


# =====================================================
# ENDPOINT 3 - VERSION DE LA API
# =====================================================

@app.get("/version")
def version():

    with tracer.start_as_current_span("consultar_version"):

        return {
            "version": VERSION
        }


# =====================================================
# ENDPOINT 4 - CONSULTAR PRODUCTOS
# =====================================================

@app.get("/productos")
def listar_productos():

    with tracer.start_as_current_span("listar_productos"):

        return productos


# =====================================================
# ENDPOINT 5 - CONSULTAR PRODUCTO POR ID
# =====================================================

@app.get("/productos/{producto_id}")
def obtener_producto(producto_id: int):

    with tracer.start_as_current_span("obtener_producto"):

        if producto_id not in productos:

            raise HTTPException(
                status_code=404,
                detail="Producto no encontrado"
            )

        return productos[producto_id]


# =====================================================
# ENDPOINT 6 - AGREGAR PRODUCTO
# =====================================================

@app.post("/productos", status_code=201)
def agregar_producto(producto: Producto):

    with tracer.start_as_current_span("agregar_producto"):

        nuevo_id = max(
            productos.keys(),
            default=0
        ) + 1

        productos[nuevo_id] = producto.model_dump()

        return {
            "mensaje": "Producto agregado correctamente",
            "id": nuevo_id,
            "producto": productos[nuevo_id]
        }


# =====================================================
# ENDPOINT 7 - PROCESAR COMPRA
# =====================================================

@app.post("/compra")
def procesar_compra(compra: Compra):

    with tracer.start_as_current_span("procesar_compra"):

        # Aplicar descuento
        subtotal = compra.precio * (
            1 - compra.descuento / 100
        )

        # Calcular IVA del 16%
        iva = subtotal * 0.16

        # Calcular total
        total = round(subtotal + iva, 2)

        return {
            "subtotal": round(subtotal, 2),
            "iva": round(iva, 2),
            "total": total
        }