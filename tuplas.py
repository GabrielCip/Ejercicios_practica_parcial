carrito = []
while True:
    try:
        producto = input("Ingrese el nombre de su producto:\t")
        precio = float(input("Inrese el precio del productor:\t"))
        palabra = str(precio)
        item = (producto, palabra)
        carrito.append(item)
        while True:
            op = input("Desea agregar mas productos?(S/N):\t")
            match op:
                case 'S':
                    break
                case 'N':
                    print(f"Los productos en tu carrito son:\t{carrito}")
    except:
        print("ERROR. Introduzca nuevamente")
