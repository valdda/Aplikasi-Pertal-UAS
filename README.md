# PERTAL - Perpustakaan Digital

PERTAL (Perpustakaan Digital) adalah aplikasi perpustakaan sederhana berbasis Python yang digunakan untuk mengelola data buku, anggota, dan peminjaman buku.

Aplikasi ini dibuat sebagai projek pembelajaran X-PPLG untuk menerapkan dasar-dasar pemrograman Python seperti variabel, tipe data, operator, percabangan, perulangan, list, dan function.

## Desain / Mockup Figma

Desain tampilan aplikasi dibuat menggunakan Figma sebagai rancangan UI/UX sebelum aplikasi dikembangkan.

[Figma Prototype](https://www.figma.com/proto/ucA8qalYMUWTgjtNIfKGfY/Untitled?node-id=53-371&p=f&t=1AN2kOjTkirUeFFa-1&scaling=min-zoom&content-scaling=fixed&page-id=0%3A1&starting-point-node-id=14%3A5)

## Use Case Diagram

Use Case Diagram digunakan untuk menggambarkan hubungan antara pengguna dengan fitur yang tersedia pada aplikasi PERTAL.

Terdapat dua aktor utama, yaitu:

- User / Anggota
- Admin / Pustakawan

User dapat melakukan pendaftaran, login, melihat buku, mencari buku, meminjam buku, mengembalikan buku, dan melihat riwayat peminjaman.

Admin dapat login, menambahkan buku, mengedit buku, menghapus buku, melihat data anggota, melihat data peminjaman, dan melihat data pengembalian.

Use Case Diagram:

![Usecase Program](Usecase.png)

## Flowchart

Flowchart digunakan untuk menggambarkan alur kerja aplikasi PERTAL, mulai dari menu utama, proses login, pemilihan menu User atau Admin, proses pengelolaan buku dan peminjaman, hingga logout.

Flowchart:

![Flowchart Program](Flowchart.png)

## Fitur User

- Daftar akun
- Login user
- Melihat daftar buku
- Mencari buku
- Meminjam buku
- Mengembalikan buku
- Melihat riwayat peminjaman
- Logout

## Fitur Admin

- Login admin
- Menambahkan buku
- Mengedit data buku
- Menghapus buku
- Melihat data anggota
- Melihat data peminjaman
- Melihat data pengembalian
- Logout

## Teknologi yang Digunakan

- Bahasa pemrograman: Python
- Platform: Terminal / Command Prompt
- Desain UI/UX: Figma
- Struktur data: List
- Konsep pemrograman: Variabel, tipe data, operator, percabangan, perulangan, dan function

## Tujuan

PERTAL dibuat untuk menerapkan konsep dasar pemrograman ke dalam sebuah aplikasi sederhana yang berkaitan dengan pengelolaan perpustakaan.

## Kekurangan

- Data masih disimpan menggunakan list sehingga data akan hilang ketika program ditutup.
- Aplikasi masih berbasis terminal.
- Belum menggunakan database.
- Sistem keamanan akun masih sederhana.

## Pengembangan Selanjutnya

Beberapa pengembangan yang dapat dilakukan adalah:

- Menggunakan database seperti SQLite atau MySQL.
- Membuat tampilan GUI atau website.
- Menambahkan tanggal peminjaman dan pengembalian.
- Menambahkan batas waktu peminjaman.
- Menambahkan sistem denda.
- Meningkatkan keamanan password.

## Fungsi yang Digunakan

Beberapa fungsi utama yang terdapat dalam program:

- `daftar_user()` untuk membuat akun user.
- `login_user()` untuk login user.
- `login_admin()` untuk login admin.
- `tampilkan_buku()` untuk menampilkan daftar buku.
- `cari_buku()` untuk mencari buku.
- `pinjam_buku()` untuk melakukan peminjaman.
- `kembalikan_buku()` untuk melakukan pengembalian.
- `riwayat()` untuk melihat riwayat peminjaman.
- `tambah_buku()` untuk menambahkan buku.
- `edit_buku()` untuk mengubah data buku.
- `hapus_buku()` untuk menghapus buku.

## Akun Admin

Username: `admin`  
Password: `admin123`

## Cara Menjalankan

1. Pastikan Python sudah terinstall.
2. Download atau clone repository PERTAL.
3. Buka folder project melalui Terminal atau Command Prompt.
4. Jalankan file Python dengan perintah:

python `main.py`

## Kesimpulan

PERTAL merupakan aplikasi perpustakaan sederhana yang dibuat untuk menerapkan dasar-dasar pemrograman Python. Aplikasi ini memiliki fitur untuk user dan admin dalam mengelola buku serta proses peminjaman dan pengembalian.

## Output

![Output 1](Output1.png)

![Output 2](Output2.png)

![Output 3](Output3.png)

![Output 4](Output4.png)

![Output 5](Output5.png)

![Output 6](Output6.png)

![Output 7](Output7.png)


