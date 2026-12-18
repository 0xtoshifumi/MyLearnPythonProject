# ============================================
# BELAJAR PYTHON DASAR — Stage 1 s/d 5
# Jalankan: source .venv/bin/activate
#           python main.py
# ============================================

# ---------- 1. VARIABEL & TIPE ----------
nama = "Toshi"          # str   : teks
umur = 25               # int   : bilangan bulat
tinggi = 170.5          # float : desimal
aktif = True            # bool  : True / False

print("Nama  :", nama)
print("Umur  :", umur)
print("Tinggi:", tinggi)
print("Aktif :", aktif)

# cek tipe data
print("Tipe umur:", type(umur))

# ---------- 2. OPERATOR ----------
a, b = 10, 3
print("\n-- Operator --")
print("Tambah :", a + b)   # 13
print("Kurang :", a - b)   # 7
print("Kali   :", a * b)   # 30
print("Bagi   :", a / b)   # 3.333...
print("Bulat  :", a // b)  # 3  (pembagian dibulatkan ke bawah)
print("Sisa   :", a % b)   # 1  (modulo / sisa bagi)
print("Pangkat:", a ** b)  # 1000
print("Sama?  :", a == 10) # True
print("Beda?  :", a != b)  # True

# ---------- 3. F-STRING ----------
print("\n-- F-string --")
print(f"Halo, nama saya {nama}, umur {umur} tahun.")
print(f"Tahun depan umurku {umur + 1}.")
print(f"Tinggi dalam cm: {tinggi:.0f} cm")  # .0f = tanpa desimal

# ---------- 4. KONDISI (if / elif / else) ----------
print("\n-- Kondisi --")
nilai = 78

if nilai >= 90:
    print("Grade: A")
elif nilai >= 80:
    print("Grade: B")
elif nilai >= 70:
    print("Grade: C")
else:
    print("Grade: D")

# gabungan kondisi
if umur >= 18 and aktif:
    print("Dewasa dan aktif")

# cek ganjil / genap (pakai sisa bagi)
angka = 7
if angka % 2 == 0:
    print(f"{angka} itu genap")
else:
    print(f"{angka} itu ganjil")

# ---------- 5. LOOP ----------
print("\n-- For loop --")
for i in range(1, 6):          # 1, 2, 3, 4, 5
    print(f"Putaran ke-{i}")

print("\n-- Loop lewat list --")
buah = ["apel", "jeruk", "mangga"]
for b in buah:
    print("Saya suka", b)

print("\n-- While loop --")
hitung = 3
while hitung > 0:
    print("Hitung mundur", hitung)
    hitung -= 1
print("Selesai!")

# ---------- 6. LIST ----------
print("\n-- List --")
angka_list = [3, 1, 4, 1, 5]
print("Isi list  :", angka_list)
print("Index 0   :", angka_list[0])      # 3 (mulai dari 0)
print("Terakhir  :", angka_list[-1])     # 5
print("Jumlah    :", len(angka_list))    # 5

angka_list.append(9)                     # tambah di akhir
print("Setelah append:", angka_list)

angka_list.remove(1)                     # hapus angka 1 (yang pertama)
print("Setelah remove:", angka_list)

angka_list.sort()                        # urutkan
print("Setelah sort  :", angka_list)
print("Jumlah semua  :", sum(angka_list))

# ---------- 7. DICT ----------
print("\n-- Dict --")
siswa = {"nama": "Toshi", "umur": 25, "kota": "Tokyo"}
print("Nama :", siswa["nama"])
print("Kota :", siswa.get("kota"))       # aman, tidak error kalau tidak ada
print("Nilai :", siswa.get("nilai", 0))  # default 0 kalau key tidak ada

siswa["nilai"] = 90                     # tambah key baru
print("Semua isi:")
for kunci, nilai_key in siswa.items():
    print(f"  {kunci} = {nilai_key}")

# ---------- 8. FUNGSI ----------
print("\n-- Fungsi --")

def sapa(nama_orang, salam="Halo"):
    """Fungsi bikin kalimat sapaan."""
    return f"{salam}, {nama_orang}!"

def luas_persegi(panjang, lebar):
    return panjang * lebar

def is_genap(n):
    return n % 2 == 0

print(sapa("Toshi"))
print(sapa("Toshi", "Oi"))
print("Luas 5x3 =", luas_persegi(5, 3))
print("10 genap?", is_genap(10))
print("7 genap?", is_genap(7))

# ---------- 9. TRY / EXCEPT ----------
print("\n-- Error handling --")

def ke_angka(teks):
    try:
        return int(teks)
    except ValueError:
        return None

print("'123' ->", ke_angka("123"))     # 123
print("'abc' ->", ke_angka("abc"))     # None (tidak crash)

print("\nSelesai belajar dasar!")
