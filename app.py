from models.barang import BarangToko
from flask import Flask, jsonify, request
from db import buat_tabel, koneksi_database

app = Flask(__name__)

# Membuat tabel database saat aplikasi dijalankan
buat_tabel()


# Halaman utama
@app.route("/")
def home():
    return """
    <h1>Sistem Informasi Stok Barang Toko</h1>
    <p>Aplikasi manajemen stok barang berhasil dijalankan.</p>
    <p>Gunakan API untuk mengelola data barang.</p>
    """


# API menampilkan seluruh barang
@app.route("/api/barang", methods=["GET"])
def tampil_barang():
    conn = koneksi_database()
    data = conn.execute("SELECT * FROM barang").fetchall()
    conn.close()

    hasil = []

    for item in data:
        barang = BarangToko(
            item["nama_barang"],
            item["kategori"],
            item["harga"],
            item["stok"]
        )

        hasil.append({
            "id": item["id"],
            "nama_barang": barang.nama_barang,
            "kategori": barang.kategori,
            "harga": barang.harga,
            "stok": barang.stok,
            "nilai_persediaan": barang.nilai_persediaan()
        })

    return jsonify({
        "status": "success",
        "data": hasil
    })


# API menambahkan barang
@app.route("/api/barang", methods=["POST"])
def tambah_barang():
    try:
        data = request.get_json()

        if not data:
            return jsonify({
                "status": "error",
                "message": "Data JSON tidak boleh kosong"
            }), 400

        nama = data.get("nama_barang")
        kategori = data.get("kategori")
        harga = data.get("harga")
        stok = data.get("stok")

        if not nama or not kategori or harga is None or stok is None:
            return jsonify({
                "status": "error",
                "message": "Semua data barang wajib diisi"
            }), 400
        barang = BarangToko(nama, kategori, harga, stok)
        if float(harga) < 0 or int(stok) < 0:
            return jsonify({
                "status": "error",
                "message": "Harga dan stok tidak boleh negatif"
            }), 400

        conn = koneksi_database()

        conn.execute("""
            INSERT INTO barang (nama_barang, kategori, harga, stok)
            VALUES (?, ?, ?, ?)
        """, (barang.nama_barang, barang.kategori, barang.harga, barang.stok))

        conn.commit()
        conn.close()

        return jsonify({
            "status": "success",
            "message": "Barang berhasil ditambahkan"
        }), 201

    except (ValueError, TypeError):
        return jsonify({
            "status": "error",
            "message": "Harga harus berupa angka dan stok harus berupa bilangan bulat"
        }), 400

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


# API mengedit data barang
@app.route("/api/barang/<int:id>", methods=["PUT"])
def edit_barang(id):
    try:
        data = request.get_json()

        if not data:
            return jsonify({
                "status": "error",
                "message": "Data JSON tidak boleh kosong"
            }), 400

        nama = data.get("nama_barang")
        kategori = data.get("kategori")
        harga = data.get("harga")
        stok = data.get("stok")

        if not nama or not kategori or harga is None or stok is None:
            return jsonify({
                "status": "error",
                "message": "Semua data wajib diisi"
            }), 400
        barang = BarangToko(nama, kategori, harga, stok)
        harga = float(harga)
        stok = int(stok)

        if harga < 0 or stok < 0:
            return jsonify({
                "status": "error",
                "message": "Harga dan stok tidak boleh negatif"
            }), 400

        conn = koneksi_database()

        cursor = conn.execute("""
            UPDATE barang
            SET nama_barang = ?,
                kategori = ?,
                harga = ?,
                stok = ?
            WHERE id = ?
        """, (barang.nama_barang, barang.kategori, barang.harga, barang.stok, id))

        conn.commit()

        if cursor.rowcount == 0:
            conn.close()
            return jsonify({
                "status": "error",
                "message": "Barang tidak ditemukan"
            }), 404

        conn.close()

        return jsonify({
            "status": "success",
            "message": "Barang berhasil diperbarui"
        }), 200

    except (ValueError, TypeError):
        return jsonify({
            "status": "error",
            "message": "Harga dan stok harus berupa angka yang valid"
        }), 400

    except Exception:
        return jsonify({
            "status": "error",
            "message": "Terjadi kesalahan pada server"
        }), 500


# API menghapus data barang
@app.route("/api/barang/<int:id>", methods=["DELETE"])
def hapus_barang(id):
    try:
        conn = koneksi_database()

        cursor = conn.execute(
            "DELETE FROM barang WHERE id = ?",
            (id,)
        )

        conn.commit()

        if cursor.rowcount == 0:
            conn.close()
            return jsonify({
                "status": "error",
                "message": "Barang tidak ditemukan"
            }), 404

        conn.close()

        return jsonify({
            "status": "success",
            "message": "Barang berhasil dihapus"
        }), 200

    except Exception:
        return jsonify({
            "status": "error",
            "message": "Terjadi kesalahan pada server"
        }), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
