# Sistem Informasi Stok Barang Toko

## Deskripsi
Aplikasi ini merupakan sistem informasi stok barang toko
berbasis web menggunakan Python dan Flask.

Sistem digunakan untuk mengelola data barang dan persediaan
melalui REST API.

## Teknologi
- Python
- Flask
- SQLite
- Docker
- Git dan GitHub

## Fitur
- Menampilkan data barang
- Menambahkan barang
- Memperbarui data barang
- Menghapus barang
- Menghitung nilai persediaan barang

## Konsep OOP
- Encapsulation
- Inheritance

## Database
Menggunakan SQLite dengan tabel barang yang memiliki
kolom id, nama_barang, kategori, harga, dan stok.

## Daftar Endpoint REST API

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | /api/barang | Menampilkan semua barang |
| POST | /api/barang | Menambahkan barang |
| PUT | /api/barang/id | Memperbarui barang |
| DELETE | /api/barang/id | Menghapus barang |

## Menjalankan Aplikasi

Jalankan aplikasi dengan perintah:

python app.py

Aplikasi berjalan pada:
http://127.0.0.1:5000
