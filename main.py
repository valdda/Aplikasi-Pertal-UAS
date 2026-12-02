buku = [
    ["Laskar Pelangi", "Andrea Hirata", 3],
    ["Laut Bercerita","Leila S. Chudori", 2],
    ["Seporsi Mie Ayam", "Brian Khrisna", 4],
    ["Sisi Tergelap Surga", "Brian Khrisna", 5]
]

anggota = []
peminjaman = []

admin_username = "admin"
admin_password = "admin123"

def daftar_user():
    print("\n========== DAFTAR USER ==========")
    username = input("Buat username : ")
    password = input("Buat password : ")
    anggota.append([username, password])
    print("\nAkun berhasil dibuat!")
    print("Silakan login menggunakan akun tersebut.")


def login_user():
    print("\n========== LOGIN USER ==========")
    username = input("Username : ")
    password = input("Password : ")
    ditemukan = False
    for user in anggota:
        if user[0] == username and user[1] == password:
            ditemukan = True
            user_menu(username)
    if ditemukan == False:
        print("\nUsername atau password salah.")


def login_admin():
    print("\n========== LOGIN ADMIN ==========")
    username = input("Username : ")
    password = input("Password : ")
    if username == admin_username and password == admin_password:
        print("\nLogin Admin berhasil!")
        admin_menu()
    else:
        print("\nUsername atau password Admin salah.")


def tampilkan_buku():
    print("\n========== DAFTAR BUKU ==========")
    if len(buku) == 0:
        print("Belum ada buku.")
    else:
        for i in range(len(buku)):
            print(
                i + 1,
                ".",
                buku[i][0],
                "| Penulis:",
                buku[i][1],
                "| Stok:",
                buku[i][2]
            )


def cari_buku():
    print("\n========== CARI BUKU ==========")
    keyword = input("Masukkan judul buku: ").lower()
    ditemukan = False
    for b in buku:
        if keyword in b[0].lower():
            print(
                "Judul:",
                b[0],
                "| Penulis:",
                b[1],
                "| Stok:",
                b[2]
            )
            ditemukan = True
    if ditemukan == False:
        print("Buku tidak ditemukan.")


def pinjam_buku(username):
    tampilkan_buku()
    if len(buku) == 0:
        return
    pilihan = int(input("\nPilih nomor buku: "))
    if pilihan >= 1 and pilihan <= len(buku):
        index = pilihan - 1
        if buku[index][2] > 0:
            buku[index][2] = buku[index][2] - 1
            peminjaman.append([
                username,
                buku[index][0],
                "Dipinjam"
            ])
            print("\nBuku berhasil dipinjam!")
        else:
            print("\nStok buku habis.")
    else:
        print("\nPilihan tidak tersedia.")


def kembalikan_buku(username):
    print("\n========== BUKU YANG DIPINJAM ==========")
    ditemukan = False
    for i in range(len(peminjaman)):

        if (
            peminjaman[i][0] == username
            and peminjaman[i][2] == "Dipinjam"
        ):

            print(
                i + 1,
                ".",
                peminjaman[i][1]
            )

            ditemukan = True

    if ditemukan == False:
        print("Kamu tidak sedang meminjam buku.")
        return

    pilihan = int(input("\nPilih nomor buku: "))
    if pilihan >= 1 and pilihan <= len(peminjaman):
        index = pilihan - 1
        if peminjaman[index][0] == username:
            judul = peminjaman[index][1]
            for b in buku:
                if b[0] == judul:
                    b[2] = b[2] + 1
                peminjaman[index][2] = "Dikembalikan"
                print("\nBuku berhasil dikembalikan!")
        else:
            print("\nData tidak sesuai.")
    else:
        print("\nPilihan tidak tersedia.")

def riwayat(username):
    print("\n========== RIWAYAT PEMINJAMAN ==========")
    ditemukan = False
    for p in peminjaman:
        if p[0] == username:
            print(
                "Buku:",
                p[1],
                "| Status:",
                p[2]
            )
            ditemukan = True
    if ditemukan == False:
        print("Belum ada riwayat peminjaman.")


def user_menu(username):
    while True:
        print("\n================================")
        print("          MENU USER")
        print("================================")
        print("Username:", username)
        print("--------------------------------")
        print("1. Lihat daftar buku")
        print("2. Cari buku")
        print("3. Pinjam buku")
        print("4. Kembalikan buku")
        print("5. Riwayat peminjaman")
        print("6. Logout")

        pilihan = input("Pilih menu: ")
        if pilihan == "1":
            tampilkan_buku()
        elif pilihan == "2":
            cari_buku()
        elif pilihan == "3":
            pinjam_buku(username)
        elif pilihan == "4":
            kembalikan_buku(username)
        elif pilihan == "5":
            riwayat(username)
        elif pilihan == "6":
            print("\nLogout berhasil.")
            break
        else:
            print("\nMenu tidak tersedia.")


def tambah_buku():
    print("\n========== TAMBAH BUKU ==========")
    judul = input("Judul buku  : ")
    penulis = input("Penulis     : ")
    stok = int(input("Jumlah stok : "))

    buku.append([
        judul,
        penulis,
        stok
    ])
    print("\nBuku berhasil ditambahkan.")


def edit_buku():
    tampilkan_buku()
    if len(buku) == 0:
        return
    pilihan = int(input("\nPilih nomor buku: "))
    if pilihan >= 1 and pilihan <= len(buku):
        index = pilihan - 1
        print("\nMasukkan data baru")
        judul = input("Judul baru   : ")
        penulis = input("Penulis baru : ")
        stok = int(input("Stok baru    : "))
        buku[index][0] = judul
        buku[index][1] = penulis
        buku[index][2] = stok
        print("\nData buku berhasil diubah.")
    else:
        print("\nPilihan tidak tersedia.")


def hapus_buku():

    tampilkan_buku()

    if len(buku) == 0:
        return

    pilihan = int(input("\nPilih nomor buku: "))

    if pilihan >= 1 and pilihan <= len(buku):

        index = pilihan - 1

        buku.pop(index)

        print("\nBuku berhasil dihapus.")

    else:

        print("\nPilihan tidak tersedia.")


def lihat_anggota():
    print("\n========== DATA ANGGOTA ==========")

    if len(anggota) == 0:

        print("Belum ada anggota.")

    else:

        for i in range(len(anggota)):

            print(
                i + 1,
                ". Username:",
                anggota[i][0]
            )


def lihat_peminjaman():
    print("\n========== DATA PEMINJAMAN ==========")
    if len(peminjaman) == 0:
        print("Belum ada data peminjaman.")
    else:
        for p in peminjaman:
            print(
                "Username:",
                p[0],
                "| Buku:",
                p[1],
                "| Status:",
                p[2]
            )


def admin_menu():
    while True:
        print("\n================================")
        print("         MENU ADMIN")
        print("================================")
        print("1. Tambah buku")
        print("2. Edit buku")
        print("3. Hapus buku")
        print("4. Data anggota")
        print("5. Data peminjaman")
        print("6. Data pengembalian")
        print("7. Logout")
        pilihan = input("Pilih menu: ")
        if pilihan == "1":
            tambah_buku()
        elif pilihan == "2":
            edit_buku()
        elif pilihan == "3":
            hapus_buku()
        elif pilihan == "4":
            lihat_anggota()
        elif pilihan == "5":
            lihat_peminjaman()
        elif pilihan == "6":
            lihat_peminjaman()
        elif pilihan == "7":
            print("\nLogout berhasil.")
            break
        else:
            print("\nMenu tidak tersedia.")


while True:
    print("\n========================================")
    print("       SELAMAT DATANG DI PERTAL")
    print("========================================")
    print("1. Daftar User")
    print("2. Login User")
    print("3. Login Admin")
    print("4. Keluar")
    pilihan = input("Pilih menu: ")
    if pilihan == "1":
        daftar_user()
    elif pilihan == "2":
        login_user()
    elif pilihan == "3":
        login_admin()
    elif pilihan == "4":
        print("\nTerima kasih telah menggunakan")
        print("Pertal (Perpustakaan Digital)")
        break
    else:
        print("\nPilihan tidak tersedia.")