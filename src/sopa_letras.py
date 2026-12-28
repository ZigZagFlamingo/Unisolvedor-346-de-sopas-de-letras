class matriz:
    def __init__(self, filas, columnas):
        self.filas = filas
        self.columnas = columnas
        self.contenido = [["" for _ in range(columnas)] for _ in range(filas)]
        self.espacios_libres = filas * columnas

    def reemplazar_arbitrario(self, fila, columna, dato):
        self.contenido[fila][columna] = dato

    # Agrega el dato a la matriz y decrementa la variable de espacios libres, solo si hay espacio
    def agregar_en_espacio_libre(self, dato):
        if not self.espacio_libre_matriz():
            raise ValueError("No hay espacio en la matriz")
        for i in range(self.filas):
            if self.espacio_libre_fila(i):
                self.reemplazar_arbitrario(i, self.espacio_libre_cercano(i), str(dato))
                self.espacios_libres -= 1
                break

    def remover_ultimo_ocupado(self):
        fila
        columna
        if self.espacio_libre_matriz():
            for i in range(self.filas):
                if self.espacio_libre_fila(i):
                    fila = i
                    columna = self.ultima_columna_ocupada_en_fila(i)
                    break
        else:  #no hay espacio libre
            fila = self.filas - 1
            columna = self.columnas - 1
        self.reemplazar_arbitrario(fila, columna, "")

    def espacio_libre_fila(self, indice_fila):
        return "" in self.contenido[indice_fila]

    def espacio_libre_matriz(self):
        hay_espacio = False
        if self.espacios_libres != 0:
            for i in range(self.filas):
                if self.espacio_libre_fila(i):
                    hay_espacio = True
                    break
        return hay_espacio

    # Para ejecutar esta función, primero se debe verificar que haya un espacio libre
    def espacio_libre_cercano(self, indice_fila):
        indice_libre = -1
        fila_de_matriz = self.contenido[indice_fila]
        try:
            indice_libre = fila_de_matriz.index("")
        except ValueError as e:
            print(e)
        return indice_libre

    def ultima_columna_ocupada_en_fila(self, indice_fila):
        ultima_columna_ocupada = self.espacio_libre_cercano(indice_fila) - 1
        if ultima_columna_ocupada < 0:
            ultima_columna_ocupada = self.columnas - 1
        return ultima_columna_ocupada

    def print(self, fila_inicio, fila_fin):
        for i in range(fila_inicio, fila_fin, 1):
            print(str(i + 1), ": ", "|", ", ".join(self.contenido[i]), "|", "\n")

mi_matriz = matriz(10, 20)

def procesador(num):
    num = 4 * (num + 1)
    while num >= 10:
        num = (num - 1) // 10 + (num - 1) % 10
    return num

for i in range(mi_matriz.espacios_libres):
    mi_matriz.agregar_en_espacio_libre(procesador(i))

mi_matriz.print(0, mi_matriz.filas)
