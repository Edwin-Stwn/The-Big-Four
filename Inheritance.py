#Membuat kelas baru tanpa harus menulis kode dari nol. Kelas anak akan mewarisi semua sifat kelas induk.
class Produk:
    def __init__(self, nama):
        self.nama = nama

    def info(self):
        print(f"Ini adalah produk: {self.nama}")

class Makanan(Produk):
    def rasa(self):
        print(f"{self.nama} rasanya manis dan gurih.")

snack = Makanan("Apem Kelor")
snack.info() 
snack.rasa() 