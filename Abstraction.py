#Membuat "kerangka" atau kontrak. Kelas induk hanya memberikan daftar fungsi yang wajib ada, tapi cara kerjanya ditentukan di kelas anak.
from abc import ABC, abstractmethod

class Bentuk(ABC):
    @abstractmethod
    def hitung_luas(self):
        pass

class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi
    
    def hitung_luas(self): 
        return self.sisi * self.sisi

kotak = Persegi(5)
print(f"Panjang Sisi : {kotak.sisi}")
print(f"Luas persegi: {kotak.hitung_luas()}")