#Codigo de Flippers

ALFABETO_MAYUSCULAS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ALFABETO_MINUSCULAS = "abcdefghijklmnopqrstuvwxyz"
TAMANO_ALFABETO = 26


def calcular_desplazamiento(llave, cifrar):
    if cifrar:
        desplazamiento = llave
    else:
        desplazamiento = -llave

    while desplazamiento < 0:
        desplazamiento = desplazamiento + TAMANO_ALFABETO

    resto = desplazamiento
    while resto >= TAMANO_ALFABETO:
        resto = resto - TAMANO_ALFABETO

    return resto


def desplazar_letra(letra, alfabeto, desplazamiento):
    posicion_actual = alfabeto.index(letra)
    nueva_posicion = posicion_actual + desplazamiento

    if nueva_posicion >= TAMANO_ALFABETO:
        nueva_posicion = nueva_posicion - TAMANO_ALFABETO

    return alfabeto[nueva_posicion]


def procesar_texto(texto, llave, cifrar):
    desplazamiento = calcular_desplazamiento(llave, cifrar)
    texto_resultado = ""

    for letra in texto:
        if letra in ALFABETO_MAYUSCULAS:
            texto_resultado = texto_resultado + desplazar_letra(letra, ALFABETO_MAYUSCULAS, desplazamiento)
        elif letra in ALFABETO_MINUSCULAS:
            texto_resultado = texto_resultado + desplazar_letra(letra, ALFABETO_MINUSCULAS, desplazamiento)
        else:
            texto_resultado = texto_resultado + letra

    return texto_resultado


def pedir_llave():
    llave_valida = False
    llave = 0

    while llave_valida == False:
        entrada = input("Ingrese la llave numerica: ")
        if entrada.lstrip("-").isdigit():
            llave = int(entrada)
            llave_valida = True
        else:
            print("Eso no es un numero valido, intente de nuevo.")

    return llave


def pedir_opcion_menu():
    opcion_valida = False
    opcion = ""

    while opcion_valida == False:
        opcion = input("Elija una opcion: ")
        opcion = opcion.strip()

        if opcion == "1" or opcion == "2" or opcion == "3" or opcion == "4":
            opcion_valida = True
        else:
            print("Opcion invalida, elija un numero del 1 al 4.")

    return opcion


def mostrar_historial(historial):
    if len(historial) == 0:
        print("")
        print("No se ha realizado ninguna operacion")
        return

    print("")
    print("El historial de esta sesion es:")
    print("")

    indice = 1
    for registro in historial:
        print(indice, "-", registro)
        indice = indice + 1


def mostrar_menu():
    print("")
    print("Programa de cifrado Cesar")
    print("1. Cifrar texto")
    print("2. Descifrar texto")
    print("3. Ver el historial de la sesion")
    print("4. Salir")


def main():
    historial = []
    continuar = True

    while continuar:
        mostrar_menu()
        opcion = pedir_opcion_menu()

        if opcion == "1" or opcion == "2":
            cifrar = (opcion == "1")

            texto_original = input("Ingresa el texto: ")
            llave = pedir_llave()

            resultado = procesar_texto(texto_original, llave, cifrar)

            if cifrar:
                operacion_texto = "CIFRADO"
            else:
                operacion_texto = "DESCIFRADO"

            print("")
            print("Operacion realizada:", operacion_texto)
            print("Texto original:", texto_original)
            print("Llave usada:", llave)
            print("Resultado:", resultado)

            registro = operacion_texto + " | entrada: " + texto_original + " | llave: " + str(llave) + " | resultado: " + resultado
            historial.append(registro)

        elif opcion == "3":
            mostrar_historial(historial)

        elif opcion == "4":
            print("")
            print("Fin :)")
            continuar = False

main()