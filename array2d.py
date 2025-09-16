# array2d.py
class Array2D:
    def __init__(self, ren, col):
        self.__rows = ren
        self.__cols = col
        self.__data = [[None for _ in range(col)] for _ in range(ren)]

    def limpiar(self, dato):
        for r in range(self.__rows):
            for c in range(self.__cols):
                self.__data[r][c] = dato

    def getRowSize(self):
        return self.__rows

    def getColSize(self):
        return self.__cols

    def setElemento(self, ren, col, dato):
        if 0 <= ren < self.__rows and 0 <= col < self.__cols:
            self.__data[ren][col] = dato
        else:
            raise IndexError("Índice fuera de rango")

    def getElemento(self, ren, col):
        if 0 <= ren < self.__rows and 0 <= col < self.__cols:
            return self.__data[ren][col]
        else:
            raise IndexError("Índice fuera de rango")

    def __str__(self):
        salida = ""
        for r in self.__data:
            salida += " ".join([str(x) if x is not None else "-" for x in r]) + "\n"
        return salida
