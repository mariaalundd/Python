class Hissi:
    def __init__(self, alin, ylin):
        self.alin = alin
        self.ylin = ylin
        self.kerros = alin

    def kerros_ylos(self):
        if self.kerros < self.ylin:
            self.kerros += 1
            print("Hissi on kerroksessa", self.kerros)

    def kerros_alas(self):
        if self.kerros > self.alin:
            self.kerros -= 1
            print("Hissi on kerroksessa", self.kerros)

    def siirry_kerrokseen(self, kohde):
        if kohde < self.alin or kohde > self.ylin:
            print("Virheellinen kerros!")
            return

        while self.kerros < kohde:
            self.kerros_ylos()

        while self.kerros > kohde:
            self.kerros_alas()


class Talo:
    def __init__(self, alin, ylin, hissien_maara):
        self.alin = alin
        self.ylin = ylin
        self.hissit = []

        for i in range(hissien_maara):
            hissi = Hissi(alin, ylin)
            self.hissit.append(hissi)

    def aja_hissia(self, hissin_numero, kohde):
        if 1 <= hissin_numero <= len(self.hissit):
            print("Ajetaan hissia", hissin_numero)
            self.hissit[hissin_numero - 1].siirry_kerrokseen(kohde)
        else:
            print("Virheellinen hissin numero!")

    def palohalytys(self):
        print("PALOHALYTYS! Kaikki hissit alas!")

        for hissi in self.hissit:
            hissi.siirry_kerrokseen(self.alin)


# MAIN THINGY

talo = Talo(1, 10, 3)

talo.aja_hissia(1, 5)
talo.aja_hissia(2, 8)
talo.aja_hissia(3, 4)

talo.palohalytys()