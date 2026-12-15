username = input("masukkan username: ")
pasword = input("masukkan password: ")

if username == "admin":

    if pasword == "123456":
        print("pasword benar")
        print("selamat datang admin")
    else:
        print("pasword salah")
else:
    print("username tidak diteukan")