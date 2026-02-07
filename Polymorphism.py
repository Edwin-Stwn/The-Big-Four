#Satu nama fungsi yang sama, tapi behaves (berperilaku) berbeda tergantung objeknya.
class Kucing:
    def bersuara(self):
        print("Meong")

class Anjing:
    def bersuara(self):
        print("Guk guk")

def cetak_suara(hewan):
    hewan.bersuara()

peliharaan = [Kucing(), Anjing()]

for h in peliharaan:
    cetak_suara(h)