kata = input("masukkan kata:")
huruf_dicari = input("masukkan huruf yang dicari: ")

for huruf in kata:
    if huruf == huruf_dicari:
        print("huruf", huruf_dicari, "ditemukan")
        break
else:
    print("huruf", huruf_dicari, "tidak ditemukan")
