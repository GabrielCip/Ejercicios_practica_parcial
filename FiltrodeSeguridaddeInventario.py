#Contexto: El cliente quiere saber, además del total, cuál fue el producto más caro que compró.
inventario = []
nombrebarato =""
producBarato = 999999999
costo = 0
while True:
    nombre = input("Ingrese el nombre del producto:\t")
    while True:
        precio = float(input("Inrgese el precio del producto:\t"))
        if precio < 1:
            print("Error. el precio no puede ser 0 o menos")
        else:
            break

    if precio <= 100:
        print("Producto de bajo valor, no se registrará en el sistema de seguridad")
    else:
        item = (nombre, precio)
        inventario.append(item)
        if precio < producBarato:
            producBarato=precio
            nombreBarato = nombre
    while True:
        op = input("Desea agregar otro producto?(S/N):\t").upper()
        if op == 'S' or op == 'N':
            break
        else:
            print("Opcion invalida")
    if op == 'N':
        break
for name,cost in inventario:
    objetos = len(name)
    costo += cost
    promedio = costo / objetos
    print(f"{name}: S/{cost}")
print(f"El producto de menor valor es {nombreBarato} y su costo es de {producBarato}")
print(f"El promedio con listas es de {promedio}")

