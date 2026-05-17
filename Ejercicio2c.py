from chessPictures import *
from interpreter import draw
import time

# Aquí simplemente tomo la reina y la repito 4 veces hacia la derecha
figura_c = queen.horizontalRepeat(4)

draw(figura_c)
time.sleep(10)