#Program Pengundian Kuis Praktikum
#Library
import random 
import datetime

#Struktur Data
peserta = ["Robiansyah", "Robianjay", "Robiancan", "Robians", "Robi"]  
soal = ("Soal 1", "Soal 2", "Soal 3", "Soal 4", "Soal 5")
pemenang = set()  

print("=" * 45)
print("   SISTEM PENGUNDIAN KUIS PRAKTIKUM")
print("=" * 45)

#Struktur Kontrol
while True:
    print("\n--- MENU UTAMA ---")
    print("[1] Tambah Peserta")
    print("[2] Undi Pemenang")
    print("[3] Keluar")
    pilihan = input("Pilih menu (1/2/3): ")
    if pilihan == "1":
        nama = input("Masukkan nama peserta: ").strip()
        if nama == "":
            print(">> Nama tidak boleh kosong!")
        elif nama in peserta:
            print(f">> '{nama}' sudah terdaftar sebagai peserta.")
        else:
            peserta.append(nama)
            print(f">> '{nama}' berhasil ditambahkan. Total peserta: {len(peserta)}")
    elif pilihan == "2":
        if len(peserta) == 0:
            print(">> Belum ada peserta! Tambahkan peserta terlebih dahulu.")
        elif pemenang == set(peserta):
            print(">> Semua peserta sudah pernah menang! Tidak bisa mengundi lagi.")
        else:
            belum_menang = [p for p in peserta if p not in pemenang]
            terpilih = random.choice(belum_menang)
            soal_terpilih = random.choice(soal)
            waktu = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
            pemenang.add(terpilih)
            print(f"\n{'=' * 40}")
            print(f"  PEMENANG TERPILIH!")
            print(f"  Nama    : {terpilih}")
            print(f"  Soal    : {soal_terpilih}")
            print(f"  Waktu   : {waktu}")
            print(f"{'=' * 40}")
    elif pilihan == "3":
        print("\nRekap Pemenang:")
        if len(pemenang) == 0:
            print(">> Belum ada pemenang.")
        else:
            for i, nama in enumerate(pemenang, 1):
                print(f"  {i}. {nama}")
        print("\nTerima kasih! Program selesai.")
        break  
    else:
        print(">> Pilihan tidak valid. Silakan pilih 1, 2, atau 3.")
