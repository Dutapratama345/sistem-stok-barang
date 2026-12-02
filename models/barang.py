
class Barang:
    def __init__(self, nama_barang, kategori, harga, stok):
        self.__nama_barang = nama_barang
        self.__kategori = kategori
        self.__harga = float(harga)
        self.__stok = int(stok)

        if self.__harga < 0 or self.__stok < 0:
            raise ValueError("Harga dan stok tidak boleh negatif")

    @property
    def nama_barang(self):
        return self.__nama_barang

    @property
    def kategori(self):
        return self.__kategori

    @property
    def harga(self):
        return self.__harga

    @property
    def stok(self):
        return self.__stok


class BarangToko(Barang):
    def nilai_persediaan(self):
        return self.harga * self.stok
