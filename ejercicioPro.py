#Contexto: Un especialista en ciberseguridad quiere llevar el control de los riesgos detectados en 
# diferentes instituciones públicas.
# Objetivo: Crea un sistema con un menú principal que se repita hasta que el usuario elija "Salir".
#Tu reto: 1. Agrega dos variables al inicio: maxCosto = 0 y instMaxCosto = "".


#ENTRADA
riesgoBajo = 0
riesgoMedio = 0
riesgoAlto = 0
costoTotal = 0
maxCosto = 0
instaMaxCosto = ""
while True:
    while True:
        print("-----------------------"+"MENU"+"-----------------------")
        print("1. Registrar Riesgo")
        print("2. Ver Reporte")
        print("3. Salir")
        opcion = int(input("Ingrese la opcion que desea realizar:\t"))
        if opcion < 1 or opcion > 3:
            print("ERROR. Ingrese una opcion valida")
        else:
            break
    match opcion:
        case 1:
            print("---------------"+"REGISTRAR RIESGO"+"---------------")
            nomInstitucion = input("Ingrese el nombre de la institución:\t")
            print("¿Cual es el nivel de riesgo?:\n1:Bajo\n2:Medio\n3:Alto")
            while True:
                nivelRiesgo = int(input("Ingrese la opcion de riesgo:\t"))
                if nivelRiesgo < 1 or nivelRiesgo > 3:
                    print("ERROR. ingrese un opcion valida")
                else:
                    break
            match nivelRiesgo:
                case 1:
                    riesgoBajo += 1
                case 2:
                    riesgoMedio += 1
                case 3:
                    riesgoAlto += 1

            while True:
                costo = float(input("Ingrese el monto de mitigación(Soles):\t"))
                if costo <= 0:
                    print("Error. El monto no puede ser 0 o menos")
                else:
                    break
            costoTotal += costo
            if costo > maxCosto:
                maxCosto = costo
                instaMaxCosto = nomInstitucion
        case 2:
            print("---------------"+"Ver Reporte"+"---------------")
            print(f"Riesgos Bajos registrados:\t{riesgoBajo}")
            print(f"Riesgos Medios registrados:\t{riesgoMedio}")
            print(f"Riesgos Altos registrados:\t{riesgoAlto}")
            print(f"Costo total acumulado(soles):\t{costoTotal}")
            sumariesgos = riesgoAlto+riesgoMedio+riesgoBajo
            if sumariesgos <= 0:
                print("No hay riesgos")
            else:
                print(f"El promedio de costo por riesgo es de {costoTotal / (riesgoBajo+riesgoMedio+riesgoAlto)}")
            print(f"El mayor costo fue para {instaMaxCosto} con un coste de {maxCosto}")
        case 3:
            print("Gracias por usar el programa :)")
            break


