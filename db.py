
import sqlite3

def koneksi_database():
    conn = sqlite3.connect("database/stok_barang.db")
    conn.row_factory = sqlite3.Row
    return conn


def buat_tabel():
    conn = koneksi_database()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS barang (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_barang TEXT NOT NULL,
            kategori TEXT NOT NULL,
            harga REAL NOT NULL,
            stok INTEGER NOT NULL
        )
    """)

    conn.commit()
    conn.close()

import sqlite3

def koneksi_database():
    conn = sqlite3.connect("database/stok_barang.db")
    conn.row_factory = sqlite3.Row
    return conn


def buat_tabel():
    conn = koneksi_database()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS barang (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_barang TEXT NOT NULL,
            kategori TEXT NOT NULL,
            harga REAL NOT NULL,
            stok INTEGER NOT NULL
        )
    """)

    conn.commit()
    conn.close()
