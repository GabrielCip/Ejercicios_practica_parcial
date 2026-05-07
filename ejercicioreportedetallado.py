carrito = []
total_pagar = 0
while True:
    nombre = input("Ingrese el nombre del producto:\t")
    while True:
        precio = float(input("Ingrese el precio del producto:\t"))
        if precio <= 0:
            print("ERROR. El precio no puede ser 0 o negativo.")
        else:
            item = (nombre, precio)
            carrito.append(item)
            break
    while True:
        op = input("Desea agregar otro producto?(s/n):\t").lower()
        if op == 's' or op == 'n':
            break
        else:
            print("Opcion invalida")
    if op == 'n':
        break
for name, cost in carrito:
    total_pagar += cost
    print(f"{name}:S/{cost}")

print(f"El costo total es de {total_pagar}")
