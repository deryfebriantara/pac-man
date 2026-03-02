# 🎮 Game Pac-Man — Proyek Belajar Coding

Game Pac-Man lengkap dengan frontend (HTML/JavaScript) dan backend (Python/Flask).

## 🚀 Cara Menjalankan

### 1. Frontend saja (tanpa highscore)

Cukup buka file `index.html` di browser — game langsung bisa dimainkan!

```bash
# Atau pakai Python HTTP server:
python -m http.server 8000
# Buka http://localhost:8000
```

### 2. Dengan Backend (highscore aktif)

```bash
# Install dependencies
pip install flask flask-cors

# Jalankan server
python server.py

# Buka index.html di browser (atau http://localhost:8000)
```

## 🎮 Cara Main

| Tombol | Fungsi |
|--------|--------|
| ← → ↑ ↓ | Gerakkan Pac-Man |
| Enter | Mulai / Restart |

## 🎯 Aturan

- Makan semua **titik** untuk menang
- Hindari **hantu** (merah, cyan, pink, oranye)
- Makan **power pellet** (titik besar berkedip) untuk bisa memakan hantu!
- Kamu punya **3 nyawa**

## 📁 Struktur File

```
game-pacman/
├── index.html      ← Game (Frontend)
├── server.py       ← Highscore server (Backend)
├── highscores.json ← Database skor (auto-generated)
└── README.md       ← File ini
```

## 🛠️ Teknologi

- **Frontend:** HTML5 Canvas, Vanilla JavaScript, Web Audio API
- **Backend:** Python 3, Flask, flask-cors
