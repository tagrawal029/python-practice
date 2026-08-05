class Fraction:

    def __init__(self, top, bottom):
        self.num = top          # the numerator is on top
        self.den = bottom     # the denominator is on the bottom

    def __str__(self):
        return str(self.num) + "/" + str(self.den)

    def getNum(self):
        return self.num

    def getDen(self):
        return self.den


p = Fraction(4, 8)

print(p)
