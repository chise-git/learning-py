angka = 1
while angka <= 5:
    print(angka)
    angka += 1 # menambahkan 1 ke angka setiap iterasi


password = ""
while password != "12345":
    password = input("masukkan pasword:")
    if password != "12345":
        print("password salah")

print("pasword benar")