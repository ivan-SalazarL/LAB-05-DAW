from chessPictures import *
from interpreter import draw
import time

# Uno el caballo normal con el caballo invertido  para armar la fila de arriba
fila_arriba = knight.join(knight.negative())

# Armo la fila de abajo al revés: primero el negro y luego el blanco
fila_abajo = knight.negative().join(knight)

# Pongo la fila de arriba sobre la fila de abajo para completar la figura
figura_a = fila_arriba.under(fila_abajo)

draw(figura_a)
time.sleep(10)