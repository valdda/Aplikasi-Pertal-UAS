# 📚 PERTAL - Perpustakaan Digital

**PERTAL (Perpustakaan Digital)** adalah aplikasi perpustakaan sederhana berbasis **Python** yang dibuat untuk membantu pengguna dalam melihat, mencari, meminjam, mengembalikan, dan melihat riwayat buku.

Aplikasi ini dibuat sebagai **projek pembelajaran X-PPLG** untuk menerapkan dasar-dasar pemrograman Python, seperti variabel, tipe data, operator, percabangan, perulangan, list, dan function.

## 🎨 Desain / Mockup Figma

Desain tampilan aplikasi dibuat menggunakan **Figma** sebagai rancangan UI/UX sebelum aplikasi dikembangkan.

🔗 **Figma:** [Link Figma akan ditambahkan di sini]

---

## 📌 Use Case Diagram

Use Case Diagram menggambarkan hubungan antara pengguna dengan fitur-fitur yang tersedia di dalam aplikasi PERTAL.

Terdapat 2 aktor utama:

- **User / Anggota** — melakukan pendaftaran, login, melihat dan mencari buku, meminjam, mengembalikan, serta melihat riwayat peminjaman.
- **Admin / Pustakawan** — mengelola data buku, anggota, peminjaman, dan pengembalian.

🔗 **Use Case Diagram:**
![Output Program](Flowchart-Perpus.drawio.png)


---

## 🔄 Flowchart

Flowchart menggambarkan alur kerja aplikasi PERTAL mulai dari menu utama, proses login, pemilihan menu User/Admin, sampai pengguna melakukan logout atau keluar dari aplikasi.

🔗 **Flowchart:** [Link / File Flowchart akan ditambahkan di sini]

---

## 👤 Fitur User

- Daftar akun
- Login user
- Melihat daftar buku
- Mencari buku
- Meminjam buku
- Mengembalikan buku
- Melihat riwayat peminjaman
- Logout

## 👨‍💼 Fitur Admin

- Login admin
- Menambahkan buku
- Mengedit data buku
- Menghapus buku
- Melihat data anggota
- Melihat data peminjaman
- Melihat data pengembalian
- Logout

---

## 🛠️ Teknologi yang Digunakan

- **Bahasa:** Python
- **Platform:** Terminal / Command Prompt
- **Desain UI/UX:** Figma
- **Data:** List / Array
- **Konsep:** Variabel, tipe data, operator, percabangan, perulangan, dan function

---

## 🎯 Tujuan

PERTAL dibuat untuk menerapkan konsep dasar pemrograman ke dalam sebuah aplikasi sederhana yang memiliki permasalahan nyata, yaitu pengelolaan data buku dan peminjaman di perpustakaan.

---

## ⚠️ Kekurangan

- Data masih disimpan di dalam list sehingga akan hilang ketika program ditutup.
- Aplikasi masih berbasis terminal dan belum menggunakan GUI.
- Belum menggunakan database.
- Sistem keamanan akun masih sederhana.

---

## 🚀 Pengembangan Selanjutnya

Aplikasi dapat dikembangkan dengan:

- Menggunakan database seperti SQLite atau MySQL.
- Membuat tampilan GUI atau website.
- Menambahkan tanggal peminjaman dan pengembalian.
- Menambahkan batas waktu peminjaman.
- Menambahkan sistem denda.
- Meningkatkan keamanan password.

---

## 📂 Struktur Program

Program PERTAL memiliki beberapa fungsi utama, antara lain:

- `daftar_user()` → membuat akun user.
- `login_user()` → melakukan login user.
- `login_admin()` → melakukan login admin.
- `tampilkan_buku()` → menampilkan daftar buku.
- `cari_buku()` → mencari buku.
- `pinjam_buku()` → melakukan peminjaman.
- `kembalikan_buku()` → melakukan pengembalian.
- `riwayat()` → melihat riwayat peminjaman.
- `tambah_buku()` → menambahkan buku.
- `edit_buku()` → mengubah data buku.
- `hapus_buku()` → menghapus buku.

> **PERTAL** dibuat sebagai projek pembelajaran untuk menerapkan dasar-dasar pemrograman Python dalam pembuatan aplikasi perpustakaan digital.
