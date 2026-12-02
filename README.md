# Aplikasi-Pertal-UAS

# PERTAL - Perpustakaan Digital

**PERTAL (Perpustakaan Digital)** adalah aplikasi perpustakaan berbasis **Python** yang dibuat untuk membantu mengelola data buku, anggota, dan peminjaman buku secara sederhana melalui **terminal**.

Aplikasi ini memiliki dua jenis pengguna, yaitu **User** dan **Admin**. User dapat membuat akun sendiri dan menggunakan fitur perpustakaan, sedangkan Admin memiliki akses untuk mengelola data buku dan melihat data anggota serta peminjaman.

## Fitur Aplikasi

### User
- Daftar akun menggunakan username dan password
- Login sebagai User
- Melihat daftar buku
- Mencari buku berdasarkan judul
- Meminjam buku
- Mengembalikan buku
- Melihat riwayat peminjaman
- Logout

### Admin
- Login menggunakan akun Admin
- Menambahkan buku
- Mengedit data buku
- Menghapus buku
- Melihat data anggota
- Melihat data peminjaman
- Melihat data pengembalian
- Logout

## Teknologi yang Digunakan

- **Bahasa Pemrograman:** Python
- **Platform:** Terminal / Command Prompt
- **Penyimpanan Data:** List/Array Python
- **Konsep Pemrograman:** Variabel, tipe data, input/output, percabangan, perulangan, function, dan operator.

## Tujuan Pembuatan

Aplikasi ini dibuat sebagai projek pembelajaran untuk menerapkan dasar-dasar pemrograman Python dalam sebuah aplikasi sederhana yang memiliki permasalahan nyata, yaitu pengelolaan perpustakaan.

Melalui aplikasi ini, pengguna dapat melakukan proses peminjaman dan pengembalian buku, sedangkan admin dapat mengelola data perpustakaan.

## Akun Admin

Akun Admin sudah tersedia secara langsung di dalam program:

```text
Username : admin
Password : admin123
```

## Cara Menjalankan

1. Pastikan Python sudah terinstall di komputer.
2. Download atau clone repository ini.
3. Buka folder project melalui VS Code atau terminal.
4. Jalankan file Python menggunakan perintah:

```bash
python nama_file.py
```

5. Aplikasi akan berjalan melalui terminal.

## Struktur Data

Data buku memiliki tiga bagian:

```text
[Judul Buku, Penulis, Stok]
```

Contoh:

```python
["Laskar Pelangi", "Andrea Hirata", 3]
```

Data peminjaman memiliki tiga bagian:

```text
[Username, Judul Buku, Status]
```

Contoh:

```python
["azam", "Laskar Pelangi", "Dipinjam"]
```

## Kekurangan Aplikasi

Aplikasi ini masih menggunakan penyimpanan data berupa **list**, sehingga data tidak tersimpan secara permanen. Jika program ditutup, data anggota, buku yang ditambahkan, dan data peminjaman akan kembali seperti kondisi awal.

Selain itu, aplikasi masih berbasis terminal dan belum menggunakan database atau tampilan GUI.

## Pengembangan Selanjutnya

Aplikasi ini dapat dikembangkan dengan:
- Menggunakan database seperti MySQL atau SQLite.
- Membuat tampilan GUI atau website.
- Menambahkan tanggal peminjaman dan pengembalian.
- Menambahkan batas waktu peminjaman.
- Menambahkan fitur denda keterlambatan.
- Menambahkan sistem keamanan password yang lebih baik.

## Tentang Project

Project ini dibuat sebagai tugas pembelajaran **Pemrograman Dasar / PPLG** untuk menerapkan konsep fundamental Python ke dalam sebuah aplikasi sederhana.
