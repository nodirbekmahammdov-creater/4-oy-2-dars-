class Xodim:
    def __init__(self, ism, maosh):
        self.ism = ism
        self.maosh = maosh

    def info(self):
        print(f"Ism: {self.ism}")
        print(f"Maosh: {self.maosh}")

    def bonus(self):  
        print(f"Bonus: {self.maosh * 0.1}")


class Dasturchi(Xodim):
    def __init__(self, ism, maosh, dasturlash_tili):
        super().__init__(ism, maosh)
        self.dasturlash_tili = dasturlash_tili

    def info(self):
        super().info()
        print(f"Dasturlash tili: {self.dasturlash_tili}")

    def bonus(self):
        print(f"Bonus: {self.maosh * 0.2}")


class Dizayner(Xodim):
    def __init__(self, ism, maosh, loyiha):
        super().__init__(ism, maosh)
        self.loyiha = loyiha

    def info(self):
        super().info()
        print(f"Loyiha: {self.loyiha}")

    def bonus(self):   # bouns -> bonus
        print(f"Bonus: {self.maosh * 0.15}")


class Menejer(Xodim):
    def __init__(self, ism, maosh, bolim):
        super().__init__(ism, maosh)
        self.bolim = bolim

    def info(self):
        super().info()
        print(f"Bo'lim: {self.bolim}")

    def bonus(self):
        print(f"Bonus: {self.maosh + 500}")


d1 = Dasturchi("Ali", 2000, "Python")
d2 = Dizayner("Vali", 1800, "Photoshop")
d3 = Menejer("Hasan", 2500, "IT")

xodimlar = [d1, d2, d3]

for xodim in xodimlar:
    print("--------------------------------")
    xodim.info()
    xodim.bonus()