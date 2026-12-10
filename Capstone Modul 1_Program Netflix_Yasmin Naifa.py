# Data awal pengguna (List)
Pengguna = ["Yasmin", "Sekar", "Elsa"]

# Data awal List Tontonan (List of Dictionaries/Dictionary yang berada dalam List)
Movies = [
    {"Judul": "Little Women", "Tahun": 2019, "Genre": "Drama", "Format": "Movie", "Detail": 135, "Country": "USA"},
    {"Judul": "The Chronicles of Narnia", "Tahun": 2005, "Genre": "Fantasy", "Format": "Series", "Detail": 3, "Country": "UK"},
    {"Judul": "The Odyssey", "Tahun": 2026, "Genre": "Fantasy", "Format": "Movie", "Detail": 172, "Country": "USA"},
    {"Judul": "Exhuma", "Tahun": 2024, "Genre": "Horror", "Format": "Movie", "Detail": 134, "Country": "South Korea"},
    {"Judul": "The Queen's Gambit", "Tahun": 2020, "Genre": "Drama", "Format": "Series", "Detail": 7, "Country": "USA"}
]

# Format Movie/Series (Tupple)
Format = ("Movie", "Series")


# CREATE: Menambahkan Pengguna
def Tambah_Pengguna():
    print("\n========== TAMBAHKAN PENGGUNA ==========")
    nama = input("Masukkan nama pengguna: ").strip()

    if nama == "":
        print("Nama tidak boleh kosong.")
    elif any(user.lower() == nama.lower() for user in Pengguna):
        print("Nama pengguna sudah tersedia.")
    else:
        Pengguna.append(nama)
        print(f"Pengguna {nama} berhasil ditambahkan!")

def Hapus_Pengguna():
    print("\n========== HAPUS PENGGUNA ==========")
    if len(Pengguna) == 0:
        print("Belum ada pengguna yang dapat dihapus.")
        return

    print("\nDaftar Pengguna:")
    for i, user in enumerate(Pengguna, start=1):
        print(f"{i}. {user}")

    try:
        pilihan = int(input("\nPilih nomor pengguna yang ingin dihapus: "))

        if 1 <= pilihan <= len(Pengguna):
            nama = Pengguna[pilihan - 1]
            konfirmasi = input(f"Apakah Anda yakin ingin menghapus pengguna {nama}? (Y/N): ").upper()
            if konfirmasi == "Y":
                Pengguna.remove(nama)
                print(f"Pengguna {nama} berhasil dihapus!")
            elif konfirmasi == "N":
                print("Penghapusan dibatalkan.")
            else:
                print("Pilihan konfirmasi tidak tersedia.")
        else:
            print("Nomor pengguna tidak ditemukan.")

    except ValueError:
        print("Masukkan nomor berupa angka.")


# Menu Edit Pengguna Netflix
def Edit_Pengguna():
    while True:
        print("\n========== EDIT PENGGUNA ==========")
        print("1. Tambahkan Pengguna")
        print("2. Hapus Pengguna")
        print("3. Kembali")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            Tambah_Pengguna()
        elif pilihan == "2":
            Hapus_Pengguna()
        elif pilihan == "3":
            break
        else:
            print("Pilihan tidak tersedia.")


# Menampilkan Watch List Pengguna
def Watch_List():
    print("\n========== Yang Ditunggu Untuk Ditonton ==========")

    if len(Movies) == 0:
        print("Belum ada film atau series.")
    else:
        print("-" * 100)
        print(
            f"{'No':<5} {'Judul':<30} {'Tahun':<6} "
            f"{'Genre':<10} {'Format':<9}"
            f"{'Detail':<15} {'Country'}"
        )
        print("-" * 100)

        for i, movie in enumerate(Movies, start=1):

            if movie["Format"] == "Movie":
                detail = f"{movie['Detail']} Minutes"
            else:
                detail = f"{movie['Detail']} Episode"

            print(
                f"{i:<5} "
                f"{movie['Judul']:<30} "
                f"{movie['Tahun']:<6} "
                f"{movie['Genre']:<10} "
                f"{movie['Format']:<9} "
                f"{detail:<15} "
                f"{movie['Country']}"
            )

        print("-" * 100)


def Pilih_Tontonan():
    while True:
        if len(Movies) == 0:
            print("\n========== LIST TONTONAN ==========")
            print("Belum ada film atau series.")
            print("\n0. Kembali ke Menu Utama")
        else:
            Watch_List()
            print("0. Kembali ke Menu Utama")

        try:
            pilihan = int(input("\nPilih nomor tontonan yang ingin diputar: "))

            if pilihan == 0:
                return True
            elif 1 <= pilihan <= len(Movies):
                movie = Movies[pilihan - 1]
                print(f"\nSelamat menonton {movie['Judul']}!")
                while True:
                    jawaban = input("\n\nApakah anda ingin menonton yang lain? (Y/N): ").upper()
                    if jawaban == "Y":
                        break
                    elif jawaban == "N":
                        print("\nTerima kasih sudah menggunakan Netflix!")
                        print("Selamat beristirahat!")
                        return False
                    else:
                        print("Masukkan Y untuk Ya atau N untuk Tidak.")
            else:
                print("Nomor tontonan tidak ditemukan.")

        except ValueError:
            print("Masukkan nomor berupa angka.")


# Menambahkan List Tontonan Baru ke dalam Watch List (CREATE)
def Tambah_List():
    print("\n========== TAMBAHKAN LIST TONTONAN ==========")

    # Memastikan judul tidak kosong
    while True:
        judul = input("Masukkan judul: ").strip()

        if judul != "":
            break
        else:
            print("Judul tidak boleh kosong. Silakan isi ulang.")

    # Memastikan tahun berupa angka
    while True:
        tahun = input("Masukkan tahun: ").strip()

        if tahun.isdigit() and int(tahun) > 0:
            tahun = int(tahun)
            break
        else:
            print("Tahun harus berupa angka positif. Silakan coba lagi.")

    # Memastikan format yang dimasukkan sesuai Data Format
    while True:
        format_baru = input("Masukkan format tontonan (Movie/Series): ").strip().capitalize()

        if format_baru in Format:
            break
        else:
            print("Format tidak valid! Silakan masukkan Movie atau Series.")

    # Memastikan detail berupa angka
    while True:
        detail = input("Masukkan detail (durasi dalam menit/jumlah episode): ").strip()

        if detail.isdigit() and int(detail) > 0:
            detail = int(detail)
            break
        else:
            print("Detail harus berupa angka positif. Silakan coba lagi.")

    # Memastikan genre tidak kosong
    while True:
        genre = input("Masukkan genre: ").strip()

        if genre != "":
            break
        else:
            print("Genre tidak boleh kosong. Silakan isi ulang.")

    # Memastikan country tidak kosong
    while True:
        country = input("Masukkan negara: ").strip()

        if country != "":
            break
        else:
            print("Negara tidak boleh kosong. Silakan isi ulang.")

    Movies.append({
        "Judul": judul,
        "Tahun": tahun,
        "Genre": genre,
        "Format": format_baru,
        "Detail": detail,
        "Country": country
    })

    print(f"{judul} berhasil ditambahkan!")

# Menghapus List Tontonan dari Watch List (DELETE)
def Hapus_List():
    print("\n========== HAPUS LIST TONTONAN ==========")

    if len(Movies) == 0:
        print("List tontonan masih kosong.")
        return

    Watch_List()
    print("0. Kembali ke Menu Utama")

    try:
        pilihan = int(input("\nMasukkan nomor tontonan yang ingin dihapus: "))
        if pilihan == 0:
            return

        if 1 <= pilihan <= len(Movies):
            movie = Movies[pilihan - 1]

            konfirmasi = input(f"Apakah kamu yakin ingin menghapus {movie['Judul']} dari daftar tontonan? (Y/N): ").upper()
            if konfirmasi == "Y":
                Movies.remove(movie)
                print(f"{movie['Judul']} berhasil dihapus!")
            elif konfirmasi == "N":
                print("Penghapusan dibatalkan.")
            else:
                print("Masukkan Y untuk Ya atau N untuk Tidak.")

        else:
            print("Nomor tontonan tidak ditemukan.")

    except ValueError:
        print("Masukkan nomor berupa angka.")


# Mengedit data List Tontonan yang sudah ada (UPDATE)
def Perbarui_List():
    print("\n========== PERBARUI DETAIL TAYANGAN ==========")

    if len(Movies) == 0:
        print("List tontonan masih kosong.")
        return

    Watch_List()
    print("0. Kembali ke Menu Utama")

    try:
        pilihan = int(input("\nMasukkan nomor tontonan yang ingin diperbarui: "))

        if pilihan == 0:
            return

        if 1 <= pilihan <= len(Movies):
            movie = Movies[pilihan - 1]

            print(f"\nMemperbarui Data: {movie['Judul']}")
            print("Kosongkan input jika tidak ingin mengubah data.")

            # Memperbarui Judul
            judul = input("Judul baru: ").strip()
            if judul != "":
                movie["Judul"] = judul

            # Memperbarui Tahun
            tahun = input("Tahun baru: ").strip()
            if tahun != "":
                try:
                    if int(tahun) > 0:
                        movie["Tahun"] = int(tahun)
                    else:
                        print("Tahun harus lebih dari 0. Tahun tidak diubah.")

                except ValueError:
                    print("Input tahun tidak valid. Tahun tidak diubah.")

            # Memperbarui Genre
            genre = input("Genre baru: ").strip()
            if genre != "":
                movie["Genre"] = genre

            # Memperbarui Format
            format_baru = input("Format baru (Movie/Series): ").strip().capitalize()

            if format_baru != "":
                if format_baru in Format:
                    movie["Format"] = format_baru
                else:
                    print("Format tidak valid. Format tidak diubah.")

            # Memperbarui Detail
            detail = input("Detail baru (durasi dalam menit/jumlah episode): ").strip()
            if detail != "":
                movie["Detail"] = detail

            # Memperbarui Country
            country = input("Country baru: ").strip()
            if country != "":
                movie["Country"] = country
            print("Detail tayangan berhasil diperbarui!")
            
        else:
            print("Nomor tontonan tidak ditemukan.")

    except ValueError:
        print("Masukkan nomor berupa angka.")

# Tampilan Halaman Menu Utama Netflix
def Menu_Utama(nama):
    while True:
        print(f"\n========== SELAMAT MENONTON, {nama.upper()}! ==========")
        print("1. Tampilan List Tontonan")
        print("2. Tambahkan List Tontonan")
        print("3. Hapus Film dari List Tontonan")
        print("4. Perbarui Detail Film/Series")
        print("5. Kembali")
        print("6. Keluar")

        pilihan = input("Pilih menu: ").strip()
        if pilihan == "1":
            lanjut = Pilih_Tontonan()
            if lanjut == False:
                return False
        elif pilihan == "2":
            Tambah_List()
        elif pilihan == "3":
            Hapus_List()
        elif pilihan == "4":
            Perbarui_List()
        elif pilihan == "5":
            break
        elif pilihan == "6":
            print("Terima kasih telah menggunakan Netflix!")
            return False
        else:
            print("Pilihan tidak tersedia.")
    return True


# Input nama pengguna yang menonton Netflix
def Pilih_Pengguna():
    while True:
        print("\n==========================================")
        print("     TUDUM! SELAMAT DATANG DI NETFLIX")
        print("==========================================")
        print("         SIAPAKAH YANG MENONTON?")

        if len(Pengguna) == 0:
            print("Belum ada pengguna.")
        else:
            for i, user in enumerate(Pengguna, start=1):
                print(f"{i}. {user}")

        print("\nA. Edit Pengguna")
        print("B. Keluar")

        pilihan = input("Siapa yang menonton? ").upper()

        if pilihan.isdigit():
            nomor = int(pilihan)
            if 1 <= nomor <= len(Pengguna):
                nama = Pengguna[nomor - 1]
                lanjut = Menu_Utama(nama)
                if lanjut == False:
                    break
            else:
                print("Nomor pengguna tidak tersedia.")
        elif pilihan == "A":
            Edit_Pengguna()
        elif pilihan == "B":
            print("Terima kasih telah menggunakan Netflix!")
            print("Kami menunggumu kembali!")
            break
        else:
            print("Pilihan tidak tersedia. Masukkan nomor, A, atau B.")


# Memanggil fungsi Pilih_Pengguna untuk memulai keseluruhan program
Pilih_Pengguna()
