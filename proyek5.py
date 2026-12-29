import json
with open("barang.json", "r") as file:
    barang = json.load(file)
def tampilan_awal():
    print("===============================")
    print("===SISTEM PENGELOLAAN BARANG===")
    print("===============================")
    print("pilihan : \n1. tambahkan barang\n2. tampilkan barang\n3. cari barang\n4. hapus barang\n 5. keluar")

def tambahkan_barang():
    jumlah_barang = int(input("berapa barang yang ditambahkan : "))
    if jumlah_barang <= 0:
        print("nilai tidak terdefinisikan")
    elif jumlah_barang > 0:
        for i in range(1, jumlah_barang + 1):
            while True:
                kondisi_sama = False
                print(f"==========informasi barang ke-{i}==========")
                try:
                    nama_barang = str(input("masukkan nama barang : "))
                    harga = float(input("masukkan harga barang : "))
                    stok = int(input("masukkan stok barang : "))
                except ValueError:
                    print("nilai yang anda masukkan salah coba lagi")
                for o in barang:
                    if o["barang"] == nama_barang:
                        print("barang sudah ada")
                        kondisi_sama = True
                        continue
                if kondisi_sama == True:
                    continue
                elif kondisi_sama == False:
                    break   
                
            barang_baru = {
                "barang": nama_barang,
                "harga": harga,
                "stok": stok
            }
            barang.append(barang_baru)
            with open("barang.json", "w") as file:
                json.dump(barang, file, indent=4)
                
tambahkan_barang()
print(barang)