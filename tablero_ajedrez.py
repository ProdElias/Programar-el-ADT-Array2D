# tablero_ajedrez.py
from array2d import Array2D

def crear_tablero():
    tablero = Array2D(8, 8)

    # Piezas negras (Unicode)
    piezas_negras = ["♜", "♞", "♝", "♛", "♚", "♝", "♞", "♜"]
    peon_negro = "♟"
    piezas_blancas = ["♖", "♘", "♗", "♕", "♔", "♗", "♘", "♖"]
    peon_blanco = "♙"

    # Fila 0 - piezas negras
    for c in range(8):
        tablero.setElemento(0, c, piezas_negras[c])
    # Fila 1 - peones negros
    for c in range(8):
        tablero.setElemento(1, c, peon_negro)

    # Fila 6 - peones blancos
    for c in range(8):
        tablero.setElemento(6, c, peon_blanco)
    # Fila 7 - piezas blancas
    for c in range(8):
        tablero.setElemento(7, c, piezas_blancas[c])

    # Casillas vacías
    for r in range(2, 6):
        for c in range(8):
            tablero.setElemento(r, c, "·")

    return tablero


if __name__ == "__main__":
    tablero = crear_tablero()
    print("Tablero de ajedrez 8x8:\n")
    print(tablero)
