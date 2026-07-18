# Validator Username — DFA (Flask)

Aplikasi web untuk memvalidasi username Sistem Informasi Akademik menggunakan
konsep **Deterministic Finite Automaton (DFA)**.

## Studi Kasus
Implementasi DFA untuk Validasi Username Sistem Informasi Akademik berbasis web.

## Aturan Bahasa
- Diawali huruf (a–z / A–Z)
- Boleh mengandung angka (0–9)
- Boleh mengandung underscore (_)
- Panjang minimal 6 karakter

## Model DFA
- **States**: q0, q1, q2, q3, q4, q5, q6 (accepting), trap (dead state)
- **Alfabet**: huruf, angka, underscore, lainnya
- **State awal**: q0
- **State akhir (accepting)**: q6
- Setiap karakter selain huruf/angka/underscore, atau karakter pertama yang
  bukan huruf, langsung membawa mesin ke state `trap` dan tidak bisa kembali.

Diagram transisi lengkap ditampilkan langsung di halaman web dan menyala
mengikuti state aktif saat pengguna mengetik.

## Instalasi & Menjalankan Lokal
```bash
python3 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python3 app.py
```
Buka `http://127.0.0.1:5000` di browser.

## Struktur Proyek
```
dfa-flask-app/
├── app.py                 # logika DFA + endpoint Flask
├── requirements.txt
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Tautan
- Aplikasi live: <isi setelah deploy ke domain .my.id>
- Video presentasi: <isi tautan YouTube>
