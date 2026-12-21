# =====================================================================
# BAB 7: Program Pencatatan Koleksi Nilai Mahasiswa (List Python)
# =====================================================================

# 1. TAHAP INISIALISASI DAN INPUT JUMLAH DATA
print("=== SISTEM PENCATATAN NILAI MAHASISWA PRODI SI ===")
jumlah_mahasiswa = int(input("Masukkan Jumlah Mahasiswa: "))

# Menginisialisasi List kosong untuk menampung koleksi nilai
daftar_nilai = []

# 2. TAHAP PROCESS (Pengumpulan Data Menggunakan 'append' dalam Perulangan)
for i in range(1, jumlah_mahasiswa + 1):
    nilai = float(input(f"Masukkan nilai tugas Mahasiswa ke-{i}: "))
    # Menambahkan nilai baru ke bagian akhir List
    daftar_nilai.append(nilai)

# 3. TAHAP PROCESSING KOLEKSI DATA (Iterasi dan Kalkulasi Rata-rata)
total_nilai = 0.0

print("\n==========================================")
print("             DAFTAR NILAI TERSIAPAN       ")
print("==========================================")

# Iterasi menampilkan isi List beserta indeksnya menggunakan enumerate
for indeks, nilai_mhs in enumerate(daftar_nilai, start=1):
    print(f"Mahasiswa Ke-{indeks} : {nilai_mhs:.2f}")
    total_nilai += nilai_mhs

# Menghitung rata-rata kelas menggunakan fungsi len()
if len(daftar_nilai) > 0:
    rata_rata = total_nilai / len(daftar_nilai)
    print("------------------------------------------")
    print(f"Total Jumlah Nilai  : {total_nilai:.2f}")
    print(f"Rata-rata Kelas     : {rata_rata:.2f}")
else:
    print("Tidak ada data nilai yang dimasukkan.")

print("==========================================")


