#Sebuah dosen ingin memiliki program sederhana untuk mengelola nilai mahasiswa. Program tersebut harus bisa menerima beberapa data nilai, 
#menghitung rata-rata, menentukan mahasiswa yang lulus, dan menampilkan laporan hasil pengolahan nilai.
mahasiswa = []

def tampilan_awal():
    print("============================")
    print("===SISTEM PENGOLAHAN DATA===")
    print("============================")
    print("pilihan : \n1. input data mahasiswan\n2. tampilkan data mahasiswa\n3. tampilkan nilai rata rata\n4. keluar")
def tambahkan_mahasiswa():
    nama_mahasiswa = str(input("masukkan nama mahasiswa :"))
    nilai = int(input1("masukkan nilai mahasiswa : "))
    mahasiswa_baru = {
        "nama": nama_mahasiswa,
        "nilai": nilai
    }
    mahasiswa.append(mahasiswa_baru)
def tampilkan_mahasiswa():
    print(mahasiswa)

while True:
    tampilan_awal()
    pilihan = int(input("masukkan pilihan : "))
    if pilihan == 1:
       tambahkan_mahasiswa()
    elif pilihan == 2:
        tampilkan_mahasiswa()
    elif pilihan == 4:
        break
        