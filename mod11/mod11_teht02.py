class Auto:
    def __init__(self, rekisteritunnus, huippunopeus):
        self.rekisteritunnus = rekisteritunnus
        self.huippunopeus = huippunopeus
        self.nopeus = 0
        self.matka = 0

    def kiihdyta(self, muutos):
        self.nopeus += muutos

        if self.nopeus > self.huippunopeus:
            self.nopeus = self.huippunopeus

        if self.nopeus < 0:
            self.nopeus = 0

    def kulje(self, tunnit):
        self.matka += self.nopeus * tunnit


class Sahkoauto(Auto):
    def __init__(self, rekisteritunnus, huippunopeus, akkukapasiteetti):
        super().__init__(rekisteritunnus, huippunopeus)
        self.akkukapasiteetti = akkukapasiteetti


class Polttomoottoriauto(Auto):
    def __init__(self, rekisteritunnus, huippunopeus, tankin_koko):
        super().__init__(rekisteritunnus, huippunopeus)
        self.tankin_koko = tankin_koko


# Paaohjelma

sahkoauto = Sahkoauto("ABC-15", 180, 52.5)
polttomoottoriauto = Polttomoottoriauto("ACD-123", 165, 32.3)

sahkoauto.kiihdyta(100)
polttomoottoriauto.kiihdyta(80)

sahkoauto.kulje(3)
polttomoottoriauto.kulje(3)

print("SAHKOAUTO")
print("Rekisteritunnus:", sahkoauto.rekisteritunnus)
print("Huippunopeus:", sahkoauto.huippunopeus, "km/h")
print("Nykyinen nopeus:", sahkoauto.nopeus, "km/h")
print("Akkukapasiteetti:", sahkoauto.akkukapasiteetti, "kWh")
print("Kuljettu matka:", sahkoauto.matka, "km")

print()

print("POLTTOMOOTTORIAUTO")
print("Rekisteritunnus:", polttomoottoriauto.rekisteritunnus)
print("Huippunopeus:", polttomoottoriauto.huippunopeus, "km/h")
print("Nykyinen nopeus:", polttomoottoriauto.nopeus, "km/h")
print("Tankin koko:", polttomoottoriauto.tankin_koko, "l")
print("Kuljettu matka:", polttomoottoriauto.matka, "km")