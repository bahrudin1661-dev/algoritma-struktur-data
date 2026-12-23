#Sebuah dosen ingin memiliki program sederhana untuk mengelola nilai mahasiswa. Program tersebut harus bisa menerima beberapa data nilai, 
#menghitung rata-rata, menentukan mahasiswa yang lulus, dan menampilkan laporan hasil pengolahan nilai.
mahasiswa = []

def tampilan_awal():
    print("============================")
    print("===SISTEM PENGOLAHAN DATA===")
    print("============================")
    print("pilihan : \n1. input data mahasiswan\n2. tampilkan data mahasiswa\n3. tampilkan nilai rata rata\n4. keluar")
def tambahkan_mahasiswa():
    jumlah_mahasiswa = int(input("masukkan berapa mahasiswa : "))
    if jumlah_mahasiswa > 0:
        for i in range(1, jumlah_mahasiswa + 1):
            nama_mahasiswa = str(input(f"masukkan nama mahasiswa ke-{i} :"))
            nilai = int(input("masukkan nilai mahasiswa : "))
            mahasiswa_baru = {
                "nama": nama_mahasiswa,
                "nilai": nilai
            }
            mahasiswa.append(mahasiswa_baru)
def tampilkan_mahasiswa():
    print(mahasiswa)
def menghitung_rata_rata(daftar):
    hasil = 0
    for mahasiswa in daftar:
        hasil += mahasiswa["nilai"]
    rata_rata = hasil / len(daftar)
    return rata_rata

while True:
    tampilan_awal()
    pilihan = int(input("masukkan pilihan : "))
    if pilihan == 1:
       tambahkan_mahasiswa()
    elif pilihan == 2:
        tampilkan_mahasiswa()
    elif pilihan == 3:
        hasil_rata_rata = menghitung_rata_rata(mahasiswa)
        print("Rata-rata nilai:", hasil_rata_rata)
    elif pilihan == 4:
        break
    else:
        break
    