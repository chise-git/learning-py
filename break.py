angka_rahasia = 7


while True:
    tebakan = int(input("masukkan angka tebakan:"))
    if tebakan == angka_rahasia:
        print("selamat anda benar")
        break # untuk menghentikan perulangan
    else:
        print("tebaka salah")