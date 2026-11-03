def main():
    print("Bienvenido a la tienda")

    precio = float(input("Ingrese el precio del producto: "))
    descuento = float(input("Ingrese el descuento: "))

    subtotal = precio - (precio * descuento / 100)
    total = subtotal * 1.16

    print("Total a pagar:", round(total, 2))


if __name__ == "__main__":
    main()