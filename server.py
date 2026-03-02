# ==========================================================
#  server.py — Backend Pac-Man! 🎮🐍
#  Ini adalah "gudang" untuk menyimpan skor pemain
# ==========================================================
#
#  Cara pakai:
#    1. Install: pip install flask flask-cors
#    2. Jalankan: python server.py
#    3. Server berjalan di http://localhost:5000
#
#  API Endpoints:
#    GET  /skor          → Lihat semua skor (urut tertinggi)
#    POST /skor          → Tambah skor baru { "nama": "...", "skor": 123 }
#    GET  /skor/top/:n   → Lihat top N skor
#    DELETE /skor        → Hapus semua skor (reset)
#    GET  /              → Cek apakah server hidup
# ==========================================================

from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import json
import os

app = Flask(__name__)
CORS(app)  # Izinkan browser mengakses server ini

# ===== FILE DATABASE SEDERHANA =====
# Skor disimpan di file JSON biar tidak hilang saat server restart
DB_FILE = "highscores.json"

def muat_skor():
    """Baca skor dari file"""
    if os.path.exists(DB_FILE):
        try:
            with open(DB_FILE, "r") as f:
                return json.load(f)
        except:
            return []
    return []

def simpan_skor(data):
    """Simpan skor ke file"""
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

# Load skor saat server start
daftar_skor = muat_skor()

# ===== ROUTE: Home =====
@app.route("/")
def home():
    return jsonify({
        "pesan": "🎮 Server Pac-Man aktif!",
        "total_skor": len(daftar_skor),
        "endpoints": {
            "GET /skor": "Lihat semua skor",
            "POST /skor": "Tambah skor baru",
            "GET /skor/top/<n>": "Lihat top N skor",
            "DELETE /skor": "Hapus semua skor"
        }
    })

# ===== ROUTE: Lihat Semua Skor =====
@app.route("/skor", methods=["GET"])
def lihat_skor():
    """
    Mengembalikan semua skor, diurutkan dari yang tertinggi.
    
    Analogi: Pelanggan datang ke jendela kasir dan bertanya
    "Siapa saja yang punya skor tinggi?"
    """
    # sorted() = urutkan daftar
    # key = berdasarkan apa? → berdasarkan "skor"
    # reverse=True = dari besar ke kecil
    skor_terurut = sorted(daftar_skor, key=lambda x: x["skor"], reverse=True)
    return jsonify(skor_terurut)

# ===== ROUTE: Tambah Skor Baru =====
@app.route("/skor", methods=["POST"])
def tambah_skor():
    """
    Menerima skor baru dan menyimpannya.
    
    Analogi: Pemain selesai main dan datang ke kasir
    "Saya mau simpan skor saya!"
    
    Body JSON: { "nama": "Budi", "skor": 1500 }
    """
    data = request.get_json()
    
    # Validasi data
    if not data:
        return jsonify({"error": "Data tidak valid!"}), 400
    
    nama = data.get("nama", "Anonim")
    skor = data.get("skor", 0)
    
    # Bersihkan nama (max 20 karakter)
    nama = str(nama).strip()[:20]
    if not nama:
        nama = "Anonim"
    
    # Pastikan skor adalah angka
    try:
        skor = int(skor)
    except:
        return jsonify({"error": "Skor harus berupa angka!"}), 400
    
    # Simpan skor baru
    entry = {
        "nama": nama,
        "skor": skor,
        "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    daftar_skor.append(entry)
    simpan_skor(daftar_skor)
    
    # Hitung ranking
    skor_terurut = sorted(daftar_skor, key=lambda x: x["skor"], reverse=True)
    ranking = next((i + 1 for i, s in enumerate(skor_terurut) if s["waktu"] == entry["waktu"] and s["nama"] == entry["nama"]), len(skor_terurut))
    
    print(f"🎮 Skor baru! {nama}: {skor} (Ranking #{ranking})")
    
    return jsonify({
        "pesan": f"Skor berhasil disimpan!",
        "ranking": ranking,
        "data": entry
    })

# ===== ROUTE: Top N Skor =====
@app.route("/skor/top/<int:n>", methods=["GET"])
def top_skor(n):
    """
    Mengembalikan top N skor.
    Contoh: GET /skor/top/5 → 5 skor tertinggi
    """
    n = min(n, 100)  # Maksimal 100
    skor_terurut = sorted(daftar_skor, key=lambda x: x["skor"], reverse=True)
    return jsonify(skor_terurut[:n])

# ===== ROUTE: Hapus Semua Skor =====
@app.route("/skor", methods=["DELETE"])
def hapus_skor():
    """Reset semua skor"""
    daftar_skor.clear()
    simpan_skor(daftar_skor)
    print("🗑️ Semua skor dihapus!")
    return jsonify({"pesan": "Semua skor berhasil dihapus!"})

# ===== JALANKAN SERVER =====
if __name__ == "__main__":
    print("=" * 50)
    print("🎮 Server Pac-Man")
    print("=" * 50)
    print(f"📊 Total skor tersimpan: {len(daftar_skor)}")
    print(f"🌐 Berjalan di http://localhost:5000")
    print(f"📝 Database: {DB_FILE}")
    print("=" * 50)
    print("Tekan Ctrl+C untuk berhenti\n")
    
    app.run(port=5000, debug=True)
