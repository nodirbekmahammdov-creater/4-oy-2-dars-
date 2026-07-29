class Hayvon:
    def __init__(self,name,yosh,rangi):
        self.name = name
        self.yosh = yosh
        self.rangi = rangi

    def info(self):
        print(f"Ism {self.name}")
        print(f"Yosh {self.yosh}")
        print(f"Rangi {self.rangi}")

class It(Hayvon):
    def vovulla(self):
        print(f"It {self.name} vovullamoqda..")

class Mushuk(Hayvon):
    def miyovla(self):
        print(f"Mushuk {self.name} miyovlamoqda ...")

print("-------------------------------------------------------------")

it = It("Oqtoy",2,"qora")
it.info()
it.vovulla() 

print("--------------------------------------------------------------")

mushuk = Mushuk("Mosh",1,"qora")
mushuk.info()
mushuk.miyovla()
print("---------------------------------------------------------------")

 
        