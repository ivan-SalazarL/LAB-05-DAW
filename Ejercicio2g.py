from chessPictures import *
from interpreter import draw
import time

# 1. Armo las bases de los casilleros vacíos (los fondos)
fondo_blanco = square.join(square.negative()).horizontalRepeat(4)
fondo_negro = square.negative().join(square).horizontalRepeat(4)

# 2. Armo el orden de las piezas principales (Torre, Caballo, Alfil, Reina, Rey...)
piezas = rock.join(knight).join(bishop).join(queen).join(king).join(bishop).join(knight).join(rock)

# Fila 8: Piezas negras estampadas sobre el fondo que empieza con blanco
fila_8 = piezas.negative().under(fondo_blanco)

# Fila 7: Fila de peones negros estampada sobre el fondo que empieza con negro
fila_7 = pawn.negative().horizontalRepeat(8).under(fondo_negro)

# Filas 6, 5, 4 y 3: Son solo los casilleros vacíos alternados
fila_6 = fondo_blanco
fila_5 = fondo_negro
fila_4 = fondo_blanco
fila_3 = fondo_negro

# Fila 2: Fila de peones blancos estampada sobre el fondo blanco
fila_2 = pawn.horizontalRepeat(8).under(fondo_blanco)

# Fila 1: Piezas blancas estampadas sobre el fondo negro
fila_1 = piezas.under(fondo_negro)

# 3. Finalmente, apilo todas las filas usando 'up' (la de arriba se pone sobre la de abajo)
tablero = fila_1.up(fila_2).up(fila_3).up(fila_4).up(fila_5).up(fila_6).up(fila_7).up(fila_8)

draw(tablero)
time.sleep(10)