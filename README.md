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

## Menjalankan Aplikasi dengan Docker

### Membuat Docker Image

docker build -t sistem-stok-barang .

### Menjalankan Container

docker run -d -p 5000:5000 --name stok-barang sistem-stok-barang

### Memeriksa Container

docker ps

Aplikasi dapat diakses melalui:
http://localhost:5000

## Penerapan Konsep Dasar Pemrograman

### 1. Variabel dan Tipe Data
Variabel digunakan untuk menyimpan data barang seperti nama barang, kategori, harga, dan stok. Tipe data yang digunakan meliputi string, integer, dan float.

### 2. Operator
Operator digunakan untuk melakukan perbandingan dan pemeriksaan data, seperti operator kurang dari (<), sama dengan (==), serta operator logika (or).

### 3. Percabangan
Percabangan if digunakan untuk memeriksa kelengkapan data, memastikan harga dan stok tidak bernilai negatif, serta memeriksa keberadaan barang.

### 4. Perulangan
Perulangan for digunakan untuk membaca setiap data barang dari database dan memasukkannya ke dalam daftar hasil.

### 5. Fungsi
Fungsi digunakan untuk memisahkan proses aplikasi, seperti menampilkan, menambahkan, mengedit, dan menghapus data barang.

### 6. Struktur Data
- List digunakan untuk menampung kumpulan data barang melalui variabel hasil.
- Dictionary digunakan untuk menyimpan data dalam format pasangan key dan value sebelum dikirim sebagai JSON.

### 7. Object-Oriented Programming (OOP)
- Encapsulation: atribut pada class Barang dibuat privat dan diakses melalui property.
- Inheritance: class BarangToko mewarisi class Barang.

### 8. Exception Handling
Try dan except digunakan untuk menangani kesalahan input maupun kesalahan server agar aplikasi dapat memberikan pesan kesalahan yang informatif.
