class Transport:
    def __init__(self,name, tezlik):
        self.name = name
        self.tezlik = tezlik


    def harakat(self):
        print(f"{self.name} {self.tezlik} bilan harakatlanmoqda...")

class Avtomobil(Transport):
    def __init__(self, name, tezlik,yonilgi_turi):
        super().__init__(name, tezlik)
        self.yonilgi_turi = yonilgi_turi

    def harakat(self):
        super().harakat()
        print(f"Avtomobil {self.name} yonilgi turi {self.yonilgi_turi}")


class Velosiped(Transport):
    def __init__(self, name, tezlik,rangi):
        super().__init__(name, tezlik)
        self.rangi =rangi

    def harakat(self):
        super().harakat()
        print(f"Velosiped {self.name} Rangi {self.rangi} harkatlanmoqda...")

print("--------------------------------------------------")
avto = Avtomobil("Damas",96,"Metan gaz")
avto.harakat()
print("--------------------------------------------------")
velo = Velosiped("Trek", 35, "qora")
velo.harakat()
print("--------------------------------------------------")
        