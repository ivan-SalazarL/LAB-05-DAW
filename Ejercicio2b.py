from chessPictures import *
from interpreter import draw
import time

# Armo la fila de arriba igual que en el ejercicio anterior
fila_arriba = knight.join(knight.negative())

# Le aplico el espejo vertical a la fila de arriba para que los caballos de abajo miren a la derecha
fila_abajo = fila_arriba.verticalMirror()

# Coloco la fila de arriba sobre la fila invertida de abajo
figura_b = fila_arriba.under(fila_abajo)

draw(figura_b)
time.sleep(10)