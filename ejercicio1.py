#Contexto: Un cliente compra tres productos diferentes en un supermercado.
#Objetivo: Crea un programa en Python que realice lo siguiente:

#ENTRADA
nombre = input("Ingrese su nombre:\t")
producto1 = float(input("Ingrese el precio del primer articulo:\t"))
producto2 = float(input("Ingrese el precio del segundo articulo:\t"))
producto3 = float(input("Ingrese el precio del tercer articulo:\t"))

#PROCESO
subtotal = producto1 + producto2 + producto3
igv = round(subtotal * 0.18,2)
total = subtotal + igv

#SALIDA
print(f"Hola {nombre}")
print(f"El subtotal de los 3 productos es {subtotal}")
print(f"El impuesto fue de {igv}")
print(f"El monto final fue de {round(total,2)}")