# Program Cek Kelayakan Pembuatan SIM

# 1. Input: Meminta nama dan usia pengguna
nama = input("Masukkan nama Anda: ")
usia = int(input("Masukkan usia Anda: "))

print("\n--- Hasil Verifikasi ---")

# 2. Proses & 3. Output
if usia >= 17:
    print(f"Selamat {nama}, Anda sudah CUKUP UMUR untuk membuat SIM.")
else:
    sisa_tahun = 17 - usia
    print(f"Maaf {nama}, Anda BELUM CUKUP UMUR untuk membuat SIM.")
    print(f"Anda harus menunggu {sisa_tahun} tahun lagi.")