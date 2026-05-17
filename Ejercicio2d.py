from chessPictures import *
from interpreter import draw
import time

# Uno un cuadrado blanco con uno negro para crear mi bloque inicial de dos cuadritos
dos_cuadritos = square.join(square.negative())

# Repito este bloque 4 veces de forma horizontal para completar la fila de 8 cuadros
figura_d = dos_cuadritos.horizontalRepeat(4)

draw(figura_d)
time.sleep(10)