#Contexto: Un vendedor desea registrar varias ventas realizadas durante el día. 
#No sabe cuántas ventas hará, así que el programa debe permitirle ingresar datos 
#hasta que él decida detenerse.
cantidadVentas = 0
totalRecaudado = 0
while True:
    while True:
        montoVenta = float(input("Ingrese el monto de venta a registrar:\t"))
        if montoVenta <= 0:
            print("ERROR. El monto no puede ser cero o negativo...")
        else:
            totalRecaudado += montoVenta
            cantidadVentas += 1
            break

    while True:
        otraVenta = input("Desea ingresar otra venta?(s/n):\t")
        mayus = otraVenta.upper()
        if mayus == 'SI' or mayus == 'S' or mayus == 'NO' or mayus == 'N':
            break
        else:
            print("ERROR. Digite nuevamente")    
    if mayus == 'NO' or mayus == 'N':
        promedioVenta = totalRecaudado / cantidadVentas
        print(f"La cantidad total de ventas realizadas es de {cantidadVentas}")
        print(f"La suma total de dinero recaudado es {totalRecaudado}")
        print(f"El promedio de venta es de {promedioVenta}")
        break
    