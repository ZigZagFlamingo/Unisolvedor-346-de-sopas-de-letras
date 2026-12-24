palabras = []

raices = []

# Usuario ingresa palabras (No quedará en la versión final, solo servirá para probar el módulo)
def llenar_palabras():

    palabra_nueva = ""

    while palabra_nueva != "uni-end":

        palabra_nueva = input("Ingresa una palabra> ")

        if palabra_nueva.isalpha() and palabra_nueva not in palabras:
            
            palabras.append(palabra_nueva)
        else: 
            if palabra_nueva != "uni-end":
                print("Plabra inválida.")


# Llegar a este punto va a requerir al menos una palabra
def llenar_raices():

    len_palabras = len(palabras)

    for i in range(0, len_palabras, 1):

        if palabras[i][0] not in raices:

            raices.append(nodo_arbol(palabras[i][0]))

class nodo_arbol:
    def __init__(self, dato):

        self.valor = dato

        self.predecesor = ""

        self.sucesores = []

    def __eq__(self, otro_nodo_arbol):

        return self.valor == otro_nodo_arbol.valor

    def agregar_predecesor(self, dato):

        self.predecesor = dato

    def agregar_sucesor(self, dato):

        self.sucesores.append(dato)

def creacion_de_ramas():

    len_palabras = len(palabras)

    posicion_lista = 0


    for i in range(len_palabras):

        len_palabra = len(palabras[i])

        posicion_lista = raices.index(nodo_arbol(palabras[i][0]))

        nodo_raiz = raices[posicion_lista]

        for j in range(1, len_palabra, 1):

            nodo = nodo_arbol(palabras[i][j])

            if nodo not in nodo_raiz.sucesores:

                nodo_raiz.agregar_sucesor(nodo)

            posicion_lista = nodo_raiz.sucesores.index(nodo)

            nodo_raiz = nodo_raiz.sucesores[posicion_lista]

        nodo_raiz.agregar_sucesor(nodo_arbol("∅"))

def impresion_rama(arbol):

    nodo_raiz = arbol[0]
    while nodo_raiz != nodo_arbol("∅"):
        print(nodo_raiz.valor)
        nodo_raiz = nodo_raiz.sucesores[0]

def imprimir_listas(lista1, lista2):

    print(lista1)

    print(lista2)

def ejecutar_modulo():

    llenar_palabras()

    llenar_raices()

    creacion_de_ramas()

    imprimir_listas(palabras, raices)

    impresion_rama(raices)

ejecutar_modulo()