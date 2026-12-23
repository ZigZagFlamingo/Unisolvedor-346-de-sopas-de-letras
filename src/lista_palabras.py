palabras = []

raices = []

# Usuario ingresa palabras (No quedará en la versión final, solo servirá para probar el módulo)
def llenar_palabras():

    palabra_nueva = ""

    while palabra_nueva != "uni-end":

        palabra_nueva = input("Ingresa una palabra> ")

        if palabra_nueva.isalpha() and palabra_nueva not in palabras:
            
            palabras.append(palabra_nueva)


# Llegar a este punto va a requerir al menos una palabra
def llenar_raices():

    len_palabras = len(palabras)

    for i in range(0, len_palabras, 1):

        if palabras[i][0] not in raices:

            raices.append(palabras[i][0])

def imprimir_listas(lista1, lista2):

    print(lista1)

    print(lista2)

def ejecutar_modulo():

    llenar_palabras()

    llenar_raices()

    imprimir_listas(palabras, raices)

ejecutar_modulo()