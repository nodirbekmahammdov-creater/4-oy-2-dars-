import math
class Shakl:
    def __init__(self,rangi):
        self.rangi = rangi

    def yuza(self):
        return 0 

class Kvadrat(Shakl):
    def __init__(self,rangi,tamon):
        super().__init__(rangi)
        self.tamon = tamon

    def yuza(self):
        print(f"Tortburchakni yuzasi: {self.tamon**2}")


class Aylana(Shakl):
    def __init__(self, rangi,radius):
        super().__init__(rangi)
        self.radius = radius

    def yuza(self):
        print(f"Aylana {(self.radius**2)*math.pi}")

class Uchburchak(Shakl):
    def __init__(self, rangi,asos,balandlik):
        super().__init__(rangi)
        self.asos = asos
        self.balandlik = balandlik

    def yuza(self):
        print(f"Uchburchak {self.asos*self.balandlik/2}")


k = Kvadrat("Kok",6)
print(f"Tortburchak rangi: {k.rangi}")
k.yuza()
print("-------------------------------------------")

a = Aylana("Qizl",4)
print(f"aylana rangi: {a.rangi}")
a.yuza()
print("-------------------------------------------")

u = Uchburchak("Yashil",4,6)
print(f"Uchburchak rangi: {u.rangi}")
u.yuza()
print("-------------------------------------------")