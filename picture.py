from colors import *

class Picture:
    def __init__(self, img):
        self.img = img

    def __eq__(self, other):
        return self.img == other.img

    def _invColor(self, color):
        if color not in inverter:
            return color
        return inverter[color]
        
    def verticalMirror(self):
        espejo = [fila[::-1] for fila in self.img]
        return Picture(espejo)

    def horizontalMirror(self):
        espejo = self.img[::-1]
        return Picture(espejo)

    def negative(self):
        negativo = ["".join([self._invColor(c) for c in fila]) for fila in self.img]
        return Picture(negativo)

    def join(self, p):
        unido = [a + b for a, b in zip(self.img, p.img)]
        return Picture(unido)

    def up(self, p):
        arriba = p.img + self.img
        return Picture(arriba)

    def under(self, p):
        superpuesto = ["".join([c1 if c1 != ' ' else c2 for c1, c2 in zip(f1, f2)]) for f1, f2 in zip(self.img, p.img)]
        return Picture(superpuesto)

    def horizontalRepeat(self, n):
        repetido = []
        for fila in self.img:
            fila_repetida = ""
            for i in range(n):
                fila_repetida = fila_repetida + fila
            repetido.append(fila_repetida) 
        return Picture(repetido)

    def verticalRepeat(self, n):
        repetido = []
        for i in range(n):
            repetido = repetido + self.img
        return Picture(repetido)