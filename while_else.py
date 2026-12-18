password_benar = "12345"
percobaan = 0
max_percobaan = 3

while percobaan < max_percobaan:
    password = input("masukkan password:")
    percobaan += 1

    if password == password_benar:
        print("login berhasil")
        break
    else:
        print("login gagal,", max_percobaan - percobaan)