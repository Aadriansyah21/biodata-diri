nama = input("Masukkan nama Anda: ")
umur = input("Masukkan umur Anda: ")
alamat = input("Masukkan alamat Anda: ")
pekerjaan = input("Masukkan pekerjaan Anda: ")
hobi = input("Masukkan hobi Anda (pisahkan dengan koma): ").split(", ")

biodata = {
    "nama": nama,
    "umur": umur,
    "alamat": alamat,
    "pekerjaan": pekerjaan,
    "hobi": hobi
}

print("\nBiodata Diri:")
for key, value in biodata.items():
    print(f"{key.capitalize()}: {value}")
