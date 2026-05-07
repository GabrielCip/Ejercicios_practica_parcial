compras = []
while True:
    producto = input("Que producto desea agregar?:\t")
    compras.append(producto)
    while True:
        agregar = input("Desea agregar mas productor?(S/N):\t")
        match agregar:
            case 'S':
                break
            case 'N':
                cantidad = len(compras)
                print(f"Total de productos {cantidad}")
                print(f"Productos comprados: {compras}")