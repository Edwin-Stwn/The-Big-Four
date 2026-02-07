# menyembunyikan data agar tidak bisa diubah sembarangan dari luar kelas.
class RekeningBank:
    def __init__(self, saldo):
        self.__saldo = saldo 

    def setor(self, jumlah):
        if jumlah > 0:
            self.__saldo += jumlah
            print(f"Setor Rp{jumlah} berhasil.")

    def get_saldo(self): 
        return self.__saldo

akun = RekeningBank(10000)
akun.setor(5000)

print(f"Saldo saat ini: {akun.get_saldo()}")