def calcular_precio(precio, descuento=0):
    validar_descuento(descuento)
    if descuento == 0:
        return precio
    if descuento == 100:
        return 0
    return precio - (precio * descuento/100)


def calcular_iva(precio):
    return precio * 1.16

def validar_descuento(descuento):
    if descuento < 0 or descuento > 100 :
        raise ValueError("El descuento debe estar entre 0 y 100")
    return True
    

def calculo_envio(subtotal):
    if subtotal < 0:
        raise ValueError("El subtotal no puede ser negativo")

    if subtotal >= 500:
        return 0

    return 80