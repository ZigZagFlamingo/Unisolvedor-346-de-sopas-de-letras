class matriz:
    def __init__(self, filas, columnas):
        self.filas = filas
        self.columnas = columnas
        self.contenido = [["" for _ in range(columnas)] for _ in range(filas)]
        self.espacios_libres = filas * columnas

    # Agrega el dato a la matriz y decrementa la variable de espacios libres, solo si hay espacio
    def agregar(self, dato):
        if not self.espacio_libre_matriz():
            raise ValueError("No hay espacio en la matriz")
        for i in range(self.filas):
            if self.espacio_libre_fila(i):
                self.contenido[i][self.espacio_libre_cercano(i)] = str(dato)
                self.espacios_libres -= 1
                break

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
    mi_matriz.agregar(procesador(i))

mi_matriz.print(0, mi_matriz.filas)
