from chessPictures import *
from interpreter import draw
import time

# Fila 8: Piezas negras (El caballo de b8 se movió)
a8 = rock.negative().under(square)
b8 = square.negative() # Casillero vacío
c8 = bishop.negative().under(square)
d8 = queen.negative().under(square.negative())
e8 = king.negative().under(square)
f8 = bishop.negative().under(square.negative())
g8 = knight.negative().under(square)
h8 = rock.negative().under(square.negative())
fila_8 = a8.join(b8).join(c8).join(d8).join(e8).join(f8).join(g8).join(h8)

# Fila 7: Peones negros (El peón de e7 se movió)
a7 = pawn.negative().under(square.negative())
b7 = pawn.negative().under(square)
c7 = pawn.negative().under(square.negative())
d7 = pawn.negative().under(square)
e7 = square.negative() # Casillero vacío
f7 = pawn.negative().under(square)
g7 = pawn.negative().under(square.negative())
h7 = pawn.negative().under(square)
fila_7 = a7.join(b7).join(c7).join(d7).join(e7).join(f7).join(g7).join(h7)

# Fila 6: Aquí llegó el Caballo negro (Cc6)
a6 = square
b6 = square.negative()
c6 = knight.negative().under(square) # Caballo negro en c6
d6 = square.negative()
e6 = square
f6 = square.negative()
g6 = square
h6 = square.negative()
fila_6 = a6.join(b6).join(c6).join(d6).join(e6).join(f6).join(g6).join(h6)

# Fila 5: Aquí llegó el Peón negro (e5)
a5 = square.negative()
b5 = square
c5 = square.negative()
d5 = square
e5 = pawn.negative().under(square.negative()) # Peón negro en e5
f5 = square
g5 = square.negative()
h5 = square
fila_5 = a5.join(b5).join(c5).join(d5).join(e5).join(f5).join(g5).join(h5)

# Fila 4: Aquí llegaron los dos Peones blancos centrales (e4 y d4)
a4 = square
b4 = square.negative()
c4 = square
d4 = pawn.under(square.negative()) # Peón blanco en d4
e4 = pawn.under(square) # Peón blanco en e4
f4 = square.negative()
g4 = square
h4 = square.negative()
fila_4 = a4.join(b4).join(c4).join(d4).join(e4).join(f4).join(g4).join(h4)

# Fila 3: Aquí llegó el Caballo blanco (Cf3)
a3 = square.negative()
b3 = square
c3 = square.negative()
d3 = square
e3 = square.negative()
f3 = knight.under(square) # Caballo blanco en f3
g3 = square.negative()
h3 = square
fila_3 = a3.join(b3).join(c3).join(d3).join(e3).join(f3).join(g3).join(h3)

# Fila 2: Peones blancos (Los peones de d2 y e2 ya no están)
a2 = pawn.under(square)
b2 = pawn.under(square.negative())
c2 = pawn.under(square)
d2 = square.negative() # Casillero vacío
e2 = square # Casillero vacío
f2 = pawn.under(square.negative())
g2 = pawn.under(square)
h2 = pawn.under(square.negative())
fila_2 = a2.join(b2).join(c2).join(d2).join(e2).join(f2).join(g2).join(h2)

# Fila 1: Piezas Blancas (El Caballo de g1 se movió)
a1 = rock.under(square.negative())
b1 = knight.under(square)
c1 = bishop.under(square.negative())
d1 = queen.under(square)
e1 = king.under(square.negative())
f1 = bishop.under(square) 
g1 = square.negative() # Casillero vacío
h1 = rock.under(square)
fila_1 = a1.join(b1).join(c1).join(d1).join(e1).join(f1).join(g1).join(h1)

# Apilamos todas las filas desde la base (fila_1) hasta arriba (fila_8)
tablero = fila_1.up(fila_2).up(fila_3).up(fila_4).up(fila_5).up(fila_6).up(fila_7).up(fila_8)

draw(tablero)
time.sleep(10)