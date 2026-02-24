text = """12345 adalah angka pertama dalam urutan. 67890 adalah angka kedua yang ditemukan.
Angka lain seperti 12345 juga muncul lagi dalam teks ini. 54321 adalah angka terakhir yang unik."""

def search_numbers(text):
    angka = []
    temp = ""
    
    for char in text:
        if char.isdigit():  # Periksa apakah karakter adalah digit (angka)
            temp += char  # Gabungkan angka berurutan
        elif temp:  # Jika ada angka yang sudah selesai, simpan
            angka.append(int(temp))
            temp = ""
    
    if temp:  # Tangani angka terakhir dalam teks
        angka.append(int(temp))
    
    return angka

angka_ditemukan = search_numbers(text)
print("============= Pencarian Tipe Data Angka =============")
print(f"Teks: \n{text}\n")
print(f"Total angka yang ditemukan: {len(angka_ditemukan)}")
print(f"Daftar angka yang ditemukan: {angka_ditemukan}")
