import json
with open("barang.json", "r") as file:
    barang = json.load(file)
def tampilan_awal():
    print("===============================")
    print("===SISTEM PENGELOLAAN BARANG===")
    print("===============================")
    print("pilihan : \n1. tambahkan barang\n2. tampilkan barang\n3. cari barang\n4. hapus barang\n 5. keluar")

def tambahkan_barang():
    jumlah_barang = int(input("berapa barang? : "))
    while True:
        for i in range(1, jumlah_barang + 1):
            print(f"==========informasi barang ke-{i}==========")
            try:
                nama_barang = str(input("masukkan nama barang : "))
                harga = float(input("masukkan harga barang : "))
                stok = int(input("masukkan stok barang : "))
            except ValueError:
                print("nilai yang anda masukkan salah coba lagi")
            barang_baru = {
                "barang": nama_barang,
                "harga": harga,
                "stok": stok
            }
            barang.append(barang_baru)
            if i == jumlah_barang:
                break   
tambahkan_barang()
