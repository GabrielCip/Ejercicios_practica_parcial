#Contexto: Una tienda de tecnología ofrece descuentos especiales según la categoría del producto que el cliente compre.

#ENTRADA
nameProduct = input("Ingrese el nombre del producto:\t")
precProduct = float(input("Ingrese el precio base del producto:\t"))
print("Que categoria es su producto?:")
print("1. Laptops")
print("2. Celulares")
print("3. Otros")
categoria = int(input("Escoja una de las opciones:\t"))

#PROCESO Y SALIDA
if categoria < 0 or categoria > 3:
    print("Categoria no válida")
    print(f"Su producto es {nameProduct} y el costo es de  {precProduct}")
else:
    match categoria:
        case 1:
            descuento = precProduct * 0.15
        case 2:
            descuento = precProduct * 0.10
        case 3:
            descuento = precProduct * 0.05
    total = precProduct - descuento
    print(f"El precio original es de {precProduct}")
    print(f"El monto del descuento aplicado es de  {descuento}")
    print(f"El precio final a pagar es de {total}")