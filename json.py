import json
with open("mahawsiswa.json", "r") as file:
    mahasiswa = json.load(file)
mahasiswa = []


jumlah_baru = 0
for i in range(jumlah_baru):
    nama = input("masukkan nama : ")
    umur = input("masukkan umur")


baru_mhs = {
    "nama": nama,
    "umur": umur
}

tambah = input