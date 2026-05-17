from chessPictures import *
from interpreter import draw
import time

# Creo la fila que empieza con blanco (como hice en el ejercicio d)
fila_blanca = square.join(square.negative()).horizontalRepeat(4)

# Creo la fila que empieza con negro (como hice en el ejercicio e)
fila_negra = square.negative().join(square).horizontalRepeat(4)

# Pongo la fila blanca sobre la negra para tener un bloque base de 2 filas
bloque_dos_filas = fila_blanca.under(fila_negra)

# Repito este bloque 2 veces hacia abajo para armar la mitad del tablero (4 filas en total)
figura_f = bloque_dos_filas.verticalRepeat(2)

draw(figura_f)
time.sleep(10)