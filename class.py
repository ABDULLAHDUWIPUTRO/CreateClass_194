class PersegiPanjang:
    def init(self, panjang, lebar):
        self.panjang = panjang
        self.lebar = lebar

    def hitung_keliling(self):
        return 2 * (self.panjang + self.lebar)

    def hitung_luas(self):
        return self.panjang * self.lebar

    def str(self):
        return f"Persegi panjang, panjang {self.panjang} cm, dan lebar {self.lebar} cm"

def Hasil():
    try:
        panjang = float(input("Masukkan panjang: "))
        lebar = float(input("Masukkan lebar: "))
        if panjang <= 0 or lebar <= 0:
            raise ValueError("Panjang dan lebar harus bernilai positif.")
        return panjang, lebar
    except ValueError as e:
        print("Input tidak valid:", e)
        return None

# Contoh penggunaan
input_data = Hasil()
if input_data:
    panjang, lebar = input_data
    pp = PersegiPanjang(panjang, lebar)
    print(pp)  # Menampilkan informasi objek
    print("Keliling:", pp.hitung_keliling())  # Menghitung keliling
    print("Luas:", pp.hitung_luas())          # Menghitung luas