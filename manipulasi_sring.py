nama = "faza"
umur = 17

pesan = "nama saya " + nama + ", umur " + str(umur)
print(pesan)

print(len(nama))
print(len(pesan))

nama = "python"

print(nama[0:3])
print(nama[:3])
print(nama[2:])
print(nama[:])

#karakter khusu di string

kalimat = "baris pertama\nbaris kedua"
print(kalimat)

kalimat = "nama:\tfaza\nUmur:\t17"
print(kalimat)

lokasi = "C:\\Users\\asus\\desktop"
print(lokasi)

# F-string

nama ="faza"
umur = 17
kota = "surabaya"

kalimat = f"nama saya {nama}, umur saya {umur}, tempat tinggal saya{kota}"
print(kalimat)

harga = 10000
jumalah = 3

total = f"total : {harga * jumalah}"
print(total)

nama = "faza"
kalimat = f"nama saya {nama.upper()}"
print(kalimat)